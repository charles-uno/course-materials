scores_on_h2: true
---

# Linux Shell

*A short command reference is included at the end of this exam.*

## Filesystem & Navigation

% TODO: review and refine exam problems
Consider the directory tree below. Your current working directory (`pwd`) is `/home/jordan/src`.

```
/home/jordan/
├── docs/
│   ├── guide.md
│   └── notes.txt
├── src/
│   ├── main.s
│   └── tests/
│       └── test1.in
└── .config
```

1. Write the **absolute path** to `test1.in`.
1. Write a **relative path** from `/home/jordan/src` to `guide.md`.
1. Starting from `/home/jordan/src`, draw or list the contents of `src/` and `src/tests/` after running the following commands:
   ```bash
   cp main.s tests/main_backup.s
   mv tests/test1.in tests/case1.in
   mkdir build
   ```
1. If you run `ls /home/jordan`, why does `.config` not appear? What flag would make it appear?

## Streams, Redirection & Piping

% TODO: review and refine exam problems
Suppose a file called `requests.log` contains the following 6 lines:

```
200 GET  /index.html
404 GET  /missing.png
500 POST /checkout
200 GET  /about.html
500 POST /checkout
404 GET  /favicon.ico
```

1. What is the exact output of:
   ```bash
   grep "404" requests.log | wc -l
   ```
1. What is the exact output of:
   ```bash
   grep "500" requests.log | sort | uniq | wc -l
   ```
1. Write a single command or pipeline that finds all lines in `requests.log` containing `GET` (and **not** `404`), and saves the result into a new file called `ok_gets.txt`.
1. What is the difference between `>` and `>>`? Why does Linux keep `stderr` separate from `stdout`?

## Variables, Exit Codes & Loops

% TODO: review and refine exam problems
1. You created a script named `check.sh` in your current directory and ran `chmod +x check.sh`.
   - What did `chmod +x` do?
   - When you type `check.sh`, the shell says `command not found`, but `./check.sh` works. Explain why in terms of `$PATH`.
1. Suppose your current directory contains the files `lab1.txt`, `lab2.txt`, `notes.md`, and `data.csv`. What exact output does the following loop print?
   ```bash
   for f in *.txt; do
       echo "Processing $f"
   done
   ```
1. In the command below, suppose `./program` exits with code `1` (failure). What prints to the screen, and why?
   ```bash
   ./program < input.txt && echo "PASSED" || echo "FAILED"
   ```

## Remote Machines

% TODO: review and refine exam problems
1. You connect to a remote machine with `ssh jordan@compute.school.edu` and then run `grep "ERROR" app.log > errors.txt`.
   - Which machine's CPU runs `grep`?
   - Which machine's disk is `errors.txt` saved on?
1. You have a 500 MB project directory on your laptop that you already copied to a remote server yesterday. Today you edited two small source files and want to update the server's copy. Should you use `scp` or `rsync`? Briefly explain why.
1. Briefly explain why learning the Linux shell is still valuable even when GUIs and LLM coding assistants exist.

---

### Command Reference

| Command / Symbol | Meaning |
|------------------|---------|
| `ls -a` | List files, including hidden files starting with `.` |
| `cp <src> <dst>` | Copy file |
| `mv <src> <dst>` | Move or rename file |
| `mkdir <dir>` | Create directory |
| `chmod +x <file>` | Make file executable |
| `grep <pat> <file>` | Print lines matching `<pat>` (`-v` inverts match, `-i` ignores case) |
| `wc -l` | Count lines |
| `sort` | Sort lines |
| `uniq` | Remove adjacent duplicate lines |
| `>` / `>>` | Redirect `stdout` to file (overwrite / append) |
| `<` / `2>` | Redirect `stdin` from file / redirect `stderr` to file |
| `\|` | Pipe `stdout` of left command into `stdin` of right command |
| `&&` / `\|\|` | Run right command only if left succeeded (exit `0`) / failed (non-zero) |
