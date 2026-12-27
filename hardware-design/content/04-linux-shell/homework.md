title: Linux Shell
date: TODO
---

Please work through each exercise individually. Compare your answers with two peers. If there is any disagreement, talk it out until everyone is on the same page.

For the hands-on exercises in GitHub Codespaces, you are **encouraged** to use AI tools when you get stuck debugging a command or syntax error! Shell scripting is a great use case for AI help because (1) there is tons of documentation in the training data, (2) you can test right away whether a command actually worked, and (3) inside a disposable Codespace you are unlikely to break anything permanent.

**However:** the exam for this chapter is **pencil-and-paper**. For the "Trace by Hand" exercises below, work them out on paper *first* before checking your answers in the terminal. That practice is what prepares you for the test.

# Filesystem & Navigation

Recommended reading: [The Missing Semester of Your CS Education, Lecture 1](https://missing.csail.mit.edu/2020/course-shell/) (first half) and Section 17.1 in [Dive Into Systems](https://diveintosystems.org/book/index.html) (TODO: verify reading)

% TODO: review and refine exercises

## Codespaces Warm-Up

Open your GitHub Codespace and open the integrated terminal. Complete the following using **only** terminal commands (no clicking in the file explorer):

1. Run `pwd`, `whoami`, and `hostname`. Record the output of each.
1. Create a directory structure `shell-lab/docs/archive` using a single `mkdir` command (hint: check `man mkdir` or `mkdir --help` for the `-p` flag).
1. Move into `shell-lab/docs`. Without using `cd` again, create an empty file called `notes.txt` inside `archive/` (hint: `touch`).
1. Rename `archive/notes.txt` to `archive/week5.txt`, then copy it up one level into `shell-lab/docs/`.
1. Run `ls -la` inside `shell-lab/`. What are `.` and `..`? Why do they show up?

## Trace by Hand: Directory Trees

Suppose your filesystem looks like this, and your current working directory (`pwd`) is `/home/sam/hw`:

```
/home/sam/
├── data/
│   ├── raw.csv
│   └── clean.csv
├── hw/
│   ├── notes.txt
│   └── draft/
│       └── lab1.txt
└── .bashrc
```

Answer these **on paper first**:

1. Write the **absolute path** to `lab1.txt`.
1. Write a **relative path** from `/home/sam/hw` to `raw.csv`.
1. Starting from `/home/sam/hw`, what does `pwd` print after running `cd draft && cd ../../data`?
1. Starting from `/home/sam/hw`, what files exist in `hw/` and `hw/draft/` after running:
   ```bash
   cp notes.txt draft/backup.txt
   mv notes.txt readme.txt
   rm draft/lab1.txt
   ```
1. If you run `ls /home/sam`, will `.bashrc` appear in the output? Why or why not?

# Streams, Redirection & Piping

Recommended reading: [The Missing Semester, Lecture 1](https://missing.csail.mit.edu/2020/course-shell/) (connecting programs / streams) and [The Linux Command Line](https://linuxcommand.org/tlcl.php) Chapter 6 ("Redirection") (TODO: verify reading)

## Log Detective (Hands-On in Codespaces)

TODO: Provide a generated `logs/server.log` file in the starter Codespace repo (approx. 1,000–2,000 lines with timestamps, log levels `INFO`/`WARN`/`ERROR`, usernames, and endpoints).

Using pipes and redirection, answer each question. Record both your **answer** and the **exact pipeline** you used:

1. How many total lines are in `logs/server.log`?
1. How many lines contain `ERROR`?
1. How many lines contain `timeout` (case-insensitive)?
1. Save all `WARN` lines into a new file called `warnings.log`. Then **append** all `ERROR` lines to the end of `warnings.log` without overwriting the warnings.
1. Extract the list of usernames from `ERROR` lines, sort them, and count how many errors each user had. Who had the most?
1. Run a command that intentionally triggers an error (for example, `ls does_not_exist.txt > out.txt`). Why did the error message still appear on your screen instead of inside `out.txt`? How would you capture the error message into `err.txt` instead?

## Trace by Hand: Pipelines

Suppose `events.txt` contains the following 7 lines:

```
INFO  alice login
ERROR bob   timeout
INFO  carol login
ERROR alice disk_full
WARN  bob   slow_query
ERROR bob   timeout
INFO  alice logout
```

Work out the exact output of each command **on paper first**:

1. `grep "ERROR" events.txt | wc -l`
1. `grep "alice" events.txt | grep -v "INFO"`
1. `grep "ERROR" events.txt | sort | uniq | wc -l`
1. Write a pipeline that prints only the **first 2** lines of `events.txt` that contain `bob`.
1. Explain the difference between `grep "ERROR" events.txt > out.txt` and `grep "ERROR" events.txt >> out.txt`.

# Variables, Exit Codes & Loops

Recommended reading: [The Missing Semester, Lecture 2](https://missing.csail.mit.edu/2020/shell-tools/) ("Shell Tools and Scripting") (TODO: verify reading)

## `$PATH` and Exit Codes

1. Run `echo $PATH` in your Codespace. List two directories that appear in your `$PATH`.
1. Run `which ls` and `which grep`. How do those results relate to `$PATH`?
1. Suppose you write a script `hello.sh` in your current directory and run `chmod +x hello.sh`. Why does typing `hello.sh` fail with `command not found`, while `./hello.sh` works?
1. Run `grep "NONEXISTENT_WORD" logs/server.log` followed immediately by `echo $?`. What number prints, and what does it mean?
1. Predict what the following command prints, then test it in your terminal:
   ```bash
   ls /tmp > /dev/null && echo "A" || echo "B"
   ls /definitely_not_real 2> /dev/null && echo "C" || echo "D"
   ```

## Mini Test Runner (Hands-On in Codespaces)

TODO: Provide a tiny precompiled program `./mystery` and 5 input files `tests/case1.in` through `tests/case5.in` in the starter Codespace repo (where one or two inputs cause `./mystery` to print to `stderr` and exit with a non-zero exit code).

Write a shell script named `run_tests.sh` that:

1. Starts with the `#!/bin/bash` shebang and is marked executable (`chmod +x`).
1. Uses a `for` loop with a wildcard (`tests/*.in`) to iterate through every `.in` file in `tests/`.
1. For each file, runs `./mystery < "$f"`, redirecting `stdout` to `"$f.out"` and `stderr` to `"$f.err"`.
1. Prints `PASS: <filename>` if `./mystery` exited with code `0`, or `FAIL: <filename>` otherwise.

Test your script by running `./run_tests.sh` and inspect the generated `.out` and `.err` files.

## Trace by Hand: Loops & Globbing

Suppose your current directory contains: `a.txt`, `b.txt`, `c.md`, `notes.txt`, and `script.sh`.

1. What files does `*.txt` match? What files does `?.txt` match?
1. Trace the exact output of:
   ```bash
   for f in *.txt; do
       echo "Checking $f"
   done
   ```
1. Why is it good practice to write `"$f"` in quotes inside a loop instead of bare `$f`?

# Remote Machines

Recommended reading: [The Missing Semester, Lecture 5](https://missing.csail.mit.edu/2020/command-line/) ("Command-line Environment" — SSH section) (TODO: verify reading)

% TODO: review and refine exercises

## Exploring Your Remote Environment

1. In your Codespace terminal, run `uname -a`, `df -h`, and `du -sh *`. In one sentence each, explain what each command told you about the machine.
1. Bundle your `shell-lab/` directory from Section 1 into a compressed archive called `shell-lab.tar.gz` using `tar -czf`. Compare the size of `shell-lab.tar.gz` to the uncompressed folder (`du -sh`).
1. Extract `shell-lab.tar.gz` into `/tmp/restore-test/` and verify that your files are intact.

## Conceptual Questions (Paper Prep)

Answer each question in 2–3 sentences:

1. You run `ssh alex@lab-server.edu` from your laptop, and once connected you run `rm -rf ~/temp` and `wc -l data.csv`. Which machine's files are modified, and which machine's CPU does the work?
1. You have a 2 GB folder of project files that you need to keep backed up to a remote server every evening, even though you only edit 2 or 3 small files each day. Would you use `scp` or `rsync`? Explain why.
1. Give two concrete situations where a developer or systems engineer needs the Linux shell even if they normally prefer GUIs and LLM coding assistants.
