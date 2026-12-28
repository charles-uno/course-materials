#!/usr/bin/env python3

import glob
import os
import re
import sys

GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
BOLD = "\033[1m"
RESET = "\033[0m"

OK = f"{GREEN}✓{RESET}"
WIP = f"{YELLOW}~{RESET}"
MISS = f"{RED}✗{RESET}"

MAX_SEC_WIDTH = 34

SUMMARY_RE = re.compile(r"\bsummary\b", re.IGNORECASE)
DISCUSSION_RE = re.compile(r"\b(discussion|group|board\s+work)\b", re.IGNORECASE)
READING_RE = re.compile(r"^\s*recommended\s+reading\s*:(.*)$", re.IGNORECASE)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace(r"\&", "&")).strip().lower()


def truncate(text: str, width: int) -> str:
    if len(text) <= width:
        return text
    return text[: width - 3] + "..."


def parse_outline(path: str) -> list[tuple[str, list[str]]]:
    chapters: list[tuple[str, list[str]]] = []
    with open(path, "r") as handle:
        for raw_line in handle:
            line = raw_line.rstrip("\n")
            if re.match(r"^#{1,2} ", line):
                title = line.lstrip("#").strip()
                chapters.append((title, []))
            elif line.startswith("- ") and chapters:
                section = line[2:].strip()
                if ":" in section:
                    continue
                chapters[-1][1].append(section)
    return chapters


def is_in_progress(body: str) -> bool:
    if "TODO" in body:
        return True
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("%"):
            continue
        return False
    return True


def parse_slides_in_section(body: str) -> list[tuple[str, str]]:
    """Return list of (title, slide_body) for ### slides in a section body."""
    lines = body.splitlines(keepends=True)
    positions: list[tuple[int, str]] = []
    for i, line in enumerate(lines):
        m = re.match(r"^###\s+(.+)$", line.strip())
        if m:
            positions.append((i, m.group(1).strip()))
    slides: list[tuple[str, str]] = []
    for idx, (line_no, title) in enumerate(positions):
        end_line = positions[idx + 1][0] if idx + 1 < len(positions) else len(lines)
        slides.append((title, "".join(lines[line_no + 1 : end_line])))
    return slides


def check_tail_slide(
    tail: list[tuple[str, str]], pattern: re.Pattern[str]
) -> str:
    matches = [body for title, body in tail if pattern.search(title)]
    if not matches:
        return MISS
    if any(is_in_progress(b) for b in matches):
        return WIP
    return OK


def check_recommended_reading(body: str) -> str:
    matches = []
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("%"):
            continue
        m = READING_RE.match(stripped)
        if m:
            matches.append(m.group(1).strip())
    if not matches:
        return MISS
    if any(not text or "TODO" in text for text in matches):
        return WIP
    return OK


def parse_md_sections(md_path: str) -> tuple[dict[int, list[str]], dict[tuple[int, str], str]]:
    """Return (headings_by_level, body_by_level_and_norm_heading)."""
    by_level: dict[int, list[str]] = {1: [], 2: []}
    bodies: dict[tuple[int, str], str] = {}
    if not os.path.isfile(md_path):
        return by_level, bodies

    with open(md_path, "r") as handle:
        lines = handle.readlines()

    pattern = re.compile(r"^(#{1,6})\s+(.+)$")
    heading_positions: list[tuple[int, int, str]] = []
    for i, line in enumerate(lines):
        m = pattern.match(line.strip())
        if m:
            lvl = len(m.group(1))
            text = m.group(2).strip()
            heading_positions.append((i, lvl, text))
            if lvl in by_level:
                by_level[lvl].append(text)

    for idx, (line_no, lvl, text) in enumerate(heading_positions):
        if lvl not in (1, 2):
            continue
        end_line = len(lines)
        for next_line_no, next_lvl, _ in heading_positions[idx + 1 :]:
            if next_lvl <= lvl:
                end_line = next_line_no
                break
        body = "".join(lines[line_no + 1 : end_line])
        key = (lvl, normalize(text))
        bodies[key] = bodies.get(key, "") + body

    return by_level, bodies


def get_section_candidates(
    key: str, by_level: dict[int, list[str]], norm_chapter_title: str
) -> list[str]:
    if key == "slides":
        return by_level[2]
    h1_non_title = [h for h in by_level[1] if normalize(h) != norm_chapter_title]
    if h1_non_title:
        return h1_non_title
    return [h for h in by_level[2] if normalize(h) != norm_chapter_title]


def find_chapter_dir(content_dir: str, idx: int, slug: str) -> tuple[str | None, bool]:
    expected = os.path.join(content_dir, f"{idx:02d}-{slug}")
    if os.path.isdir(expected):
        return expected, True
    matches = sorted(glob.glob(os.path.join(content_dir, f"*-{slug}")))
    if matches:
        return matches[0], False
    return None, False


def main() -> int:
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    outline_path = os.path.join(root, "outline.md")
    content_dir = os.path.join(root, "content")

    chapters = parse_outline(outline_path)
    missing_chapters = 0
    missing_items = 0
    wip_items = 0
    unexpected_items = 0
    total_sections = 0
    covered_sections = 0

    resolved = []
    for idx, (title, sections) in enumerate(chapters, start=1):
        slug = slugify(title)
        expected_name = f"{idx:02d}-{slug}"
        ch_dir, exact = find_chapter_dir(content_dir, idx, slug)
        dir_name = os.path.basename(ch_dir) if ch_dir else expected_name
        resolved.append((title, sections, ch_dir, exact, expected_name, dir_name))

    dir_width = max((len(r[5]) for r in resolved), default=len("Chapter"))
    sec_width = min(
        MAX_SEC_WIDTH,
        max((len(s) for _, secs, *_ in resolved for s in secs), default=len("Section")),
    )

    cols = [("slides", 7), ("sum", 4), ("disc", 5), ("hw", 3), ("read", 5), ("exam", 4)]
    col_header = " ".join(name.ljust(w) for name, w in cols)
    print(f"{BOLD}{'Chapter'.ljust(dir_width)}  {'Section'.ljust(sec_width)}  {col_header}{RESET}")

    for title, sections, ch_dir, exact, expected_name, dir_name in resolved:
        norm_title = normalize(title)
        if ch_dir is None:
            print(f"{RED}{expected_name}: directory missing{RESET}\n")
            missing_chapters += 1
            missing_items += len(sections) * len(cols)
            total_sections += len(sections)
            continue

        files = {
            "slides": (os.path.join(ch_dir, "slides.md"), (2,)),
            "hw": (os.path.join(ch_dir, "homework.md"), (1, 2)),
            "exam": (os.path.join(ch_dir, "exam.md"), (1, 2)),
        }
        parsed = {k: parse_md_sections(p) for k, (p, _) in files.items()}
        by_level = {k: parsed[k][0] for k in files}
        bodies = {k: parsed[k][1] for k in files}

        ch_col = dir_name.ljust(dir_width)
        for sec in sections:
            total_sections += 1
            norm_sec = normalize(sec)
            statuses = {}
            sec_ok = True
            matched: dict[str, list[str]] = {}
            for key in ("slides", "hw", "exam"):
                _, lvls = files[key]
                matched_bodies = [
                    bodies[key][(lvl, norm_sec)]
                    for lvl in lvls
                    if (lvl, norm_sec) in bodies[key]
                ]
                matched[key] = matched_bodies
                if not matched_bodies:
                    statuses[key] = MISS
                    sec_ok = False
                    missing_items += 1
                elif any(is_in_progress(b) for b in matched_bodies):
                    statuses[key] = WIP
                    sec_ok = False
                    wip_items += 1
                else:
                    statuses[key] = OK

            tail = parse_slides_in_section("".join(matched["slides"]))[-2:] if matched["slides"] else []
            for col, regex in (("sum", SUMMARY_RE), ("disc", DISCUSSION_RE)):
                st = check_tail_slide(tail, regex)
                statuses[col] = st
                if st == MISS:
                    sec_ok = False
                    missing_items += 1
                elif st == WIP:
                    sec_ok = False
                    wip_items += 1

            read_st = check_recommended_reading("".join(matched["hw"])) if matched["hw"] else MISS
            statuses["read"] = read_st
            if read_st == MISS:
                sec_ok = False
                missing_items += 1
            elif read_st == WIP:
                sec_ok = False
                wip_items += 1

            if sec_ok:
                covered_sections += 1
            label = truncate(sec, sec_width).ljust(sec_width)
            cells = " ".join(statuses[name] + " " * (w - 1) for name, w in cols)
            print(f"{ch_col}  {label}  {cells}")

        expected_norm = {normalize(s) for s in sections}
        unexpected_in = []
        for key in ("slides", "hw", "exam"):
            if not os.path.isfile(files[key][0]):
                continue
            candidates = get_section_candidates(key, by_level[key], norm_title)
            extras = [
                h for h in candidates
                if normalize(h) not in expected_norm and ":" not in h
            ]
            if extras:
                unexpected_items += len(extras)
                unexpected_in.append(key)
        if unexpected_in:
            print(f"{YELLOW}NOTE: unexpected sections in {', '.join(unexpected_in)}{RESET}")
        if not exact:
            print(f"{YELLOW}NOTE: {dir_name} expected to be named {expected_name}{RESET}")
        print()

    print(
        f"{BOLD}Summary:{RESET} {covered_sections}/{total_sections} sections done "
        f"({missing_chapters} missing chapter dirs, {missing_items} missing, "
        f"{wip_items} in progress, {unexpected_items} unexpected)"
    )
    print(f"Legend: {OK} done  {WIP} in progress (empty/TODO)  {MISS} missing")
    return 0 if (
        missing_chapters == 0
        and missing_items == 0
        and wip_items == 0
        and unexpected_items == 0
    ) else 1


if __name__ == "__main__":
    sys.exit(main())
