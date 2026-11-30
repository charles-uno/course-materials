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


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace(r"\&", "&")).strip().lower()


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
    # In homework/exam, sections are `#` if non-chapter `#` headings exist;
    # otherwise fall back to `##` (for files where `#` is the chapter title).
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

    for idx, (title, sections) in enumerate(chapters, start=1):
        slug = slugify(title)
        norm_title = normalize(title)
        ch_dir, exact = find_chapter_dir(content_dir, idx, slug)
        expected_name = f"{idx:02d}-{slug}"

        if ch_dir is None:
            print(f"{BOLD}{RED}✗ {expected_name}{RESET} ({title}) — directory missing")
            missing_chapters += 1
            missing_items += len(sections) * 3
            total_sections += len(sections)
            continue

        dir_name = os.path.basename(ch_dir)
        header = f"{BOLD}{dir_name}{RESET} ({title})"
        if not exact:
            header += f" {YELLOW}[expected {expected_name}]{RESET}"
        print(header)

        files = {
            "slides": (os.path.join(ch_dir, "slides.md"), (2,)),
            "hw": (os.path.join(ch_dir, "homework.md"), (1, 2)),
            "exam": (os.path.join(ch_dir, "exam.md"), (1, 2)),
        }
        parsed = {k: parse_md_sections(p) for k, (p, _) in files.items()}
        by_level = {k: parsed[k][0] for k in files}
        bodies = {k: parsed[k][1] for k in files}

        print("  slides  hw    exam  section")
        for sec in sections:
            total_sections += 1
            norm_sec = normalize(sec)
            row = []
            sec_ok = True
            for key in ("slides", "hw", "exam"):
                _, lvls = files[key]
                matched_bodies = [
                    bodies[key][(lvl, norm_sec)]
                    for lvl in lvls
                    if (lvl, norm_sec) in bodies[key]
                ]
                if not matched_bodies:
                    row.append(MISS)
                    sec_ok = False
                    missing_items += 1
                elif any(is_in_progress(b) for b in matched_bodies):
                    row.append(WIP)
                    sec_ok = False
                    wip_items += 1
                else:
                    row.append(OK)
            if sec_ok:
                covered_sections += 1
            print(f"  {row[0]}       {row[1]}     {row[2]}     {sec}")

        expected_norm = {normalize(s) for s in sections}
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
                print(f"  {YELLOW}unexpected ({key}):{RESET} {', '.join(extras)}")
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
