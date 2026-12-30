beamer: true
---

# Linux Shell




% ## files and directories
% metadata: name, size, type, timestamp
% permissions
% directories
% journaling
% allocation. contiguous, linked, indexed




### Why Learn the Command Line?

GUIs and LLMs are incredible tools. Most of the time, you should use them!

So why bother learning the Linux shell?

- Sometimes you have to work on a machine where no GUI is installed (cloud servers, embedded devices, lab machines)
- Sometimes no AI assistant is integrated yet—or *you* are the one setting the system up
- Many developer tools (compilers, git, test runners, deployment scripts) live in the terminal
- Text commands are repeatable, scriptable, and fast

### Our Environment: GitHub Codespaces

For this chapter and Assembly next week, we'll be working in **GitHub Codespaces**.

- A Codespace gives you a fresh Linux machine in the cloud with the tools we need already installed
- You can open a terminal right inside VS Code
- Everything you type in that terminal runs on that remote Linux machine, not your laptop

## The Filesystem

### Anatomy of a Prompt

When you open a terminal, you see a **prompt** waiting for your command. For example:

```
alice@codespace-123:~/project$
```

- `alice` — your username (`whoami`)
- `codespace-123` — the machine's hostname (`hostname`)
- `~/project` — your current working directory (`pwd`)
- `$` — ready for input (`#` usually means you are the `root` administrator)

### The Directory Tree

Linux organizes all files into a single tree starting at the **root** directory `/`.

- `/` — root of the entire filesystem
- `/home/alice` (shorthand: `~`) — your home directory
- `/etc` — system configuration files
- `/tmp` — temporary files (often wiped on reboot)
- `/usr/bin` — installed programs

Notice: no `C:\` drive letters, and forward slashes `/` everywhere.

### Absolute vs. Relative Paths

- **Absolute path**: starts at `/` and works from anywhere
  - `/home/alice/lab/notes.txt`
- **Relative path**: starts from your current working directory
  - `notes.txt` (in the current directory)
  - `./notes.txt` (`.` means "this directory")
  - `../other/data.csv` (`..` means "parent directory")

Files whose names start with a dot (like `.bashrc` or `.gitignore`) are **hidden** by default. Use `ls -a` to see them.

### Common Commands

| Command | What it does |
|---------|--------------|
| `pwd` | Print working directory (where am I?) |
| `ls`, `ls -la` | List files (`-l` long details, `-a` include hidden) |
| `cd <dir>` | Change directory (`cd ..`, `cd ~`, `cd -`) |
| `mkdir <dir>` | Create a new directory |
| `cp <src> <dst>` | Copy a file (`cp -r` for directories) |
| `mv <src> <dst>` | Move or rename a file/directory |
| `rm <file>` | Delete a file (`rm -r` for directories — careful, no trash can!) |
| `cat`, `less` | Print a file / scroll through a long file |

### Getting Help

You are **not** expected to memorize every flag for every command.

- `man ls` — open the manual page for `ls` (press `q` to quit)
- `ls --help` — print a shorter usage summary
- Tab completion — press `Tab` to autocomplete filenames and commands
- Up/Down arrows — cycle through previous commands

### File Permissions (The Short Version)

Running `ls -l` shows permissions on the left, like `-rwxr-xr--`:

- `r` — **read** (view file contents / list directory)
- `w` — **write** (modify file / add or delete files in directory)
- `x` — **execute** (run as a program or script / `cd` into a directory)

Three groups: **owner**, **group**, **everyone else**.

Most common command you'll need:
```
chmod +x myscript.sh
```
This marks a file as executable so the shell will let you run it.

### Summary

% TODO: review and refine section slides & summary
- The shell is a text interface to the operating system
- Linux files live in one tree rooted at `/`
- Paths can be absolute (`/home/alice/...`) or relative (`../data`)
- Core commands (`pwd`, `ls`, `cd`, `mkdir`, `cp`, `mv`, `rm`, `cat`) cover 80% of daily navigation
- `chmod +x` makes a script or program executable

### Group Work

% TODO: create maze/ starter files in Codespaces repo and refine prompt
Open your GitHub Codespace terminal (do **not** use the VS Code file explorer sidebar!). With a partner:

- Run `pwd` and `ls -la` to see where you are and what's hidden
- Navigate into the `maze/` folder and find the hidden file containing the secret word
- Copy that file into a new folder called `found/` in your home directory (`~/found/`)
- Check what `ls -l` shows for the file's permissions

## Commands and Redirects

### The Unix Philosophy

Instead of one giant program that does everything, Linux gives you lots of small programs that each do **one thing well**.

The magic is that they all speak the same language: **plain text**, line by line.

That means you can snap them together like LEGO bricks.

### Standard Streams

Every command you run gets three text channels automatically:

- **stdin** (0) — standard input (default: your keyboard)
- **stdout** (1) — standard output (default: your screen)
- **stderr** (2) — standard error (default: also your screen, but separate from `stdout`)

Why separate `stdout` and `stderr`?

### Standard Streams

Why separate `stdout` and `stderr`?

- So error messages don't silently corrupt your data when you save output to a file or pass it to another program!
- You can capture normal output in one place and error logs in another.

### Redirection

You can reroute a command's streams to/from files:

- `cmd > out.txt` — write `stdout` to `out.txt` (**overwrites** existing file)
- `cmd >> out.txt` — **append** `stdout` to `out.txt`
- `cmd < in.txt` — read `stdin` from `in.txt`
- `cmd 2> err.txt` — write `stderr` to `err.txt`

Be careful with `>` — it overwrites without asking!

### Piping

The **pipe** operator `|` connects the `stdout` of one command directly to the `stdin` of the next:

```
cat access.log | grep "ERROR" | wc -l
```

Read it left to right:
1. Read `access.log`
2. Keep only lines containing `"ERROR"`
3. Count how many lines are left (`wc -l`)

### Common Filters to Pipe Into

| Command | What it does |
|---------|--------------|
| `grep <pattern>` | Keep lines matching a pattern (`-i` case-insensitive, `-v` invert) |
| `wc -l` | Count lines (`-w` words, `-c` bytes) |
| `head -n 10` | Keep the first 10 lines |
| `tail -n 10` | Keep the last 10 lines |
| `sort` | Sort lines alphabetically (`-n` numerically, `-r` reverse) |
| `uniq` | Collapse *adjacent* duplicate lines (`-c` count occurrences) |
| `cut -d',' -f2` | Extract column 2 of comma-separated text |

Notice why `sort | uniq` is such a common pair!

### Example: Log Analysis in One Line

Suppose `logins.txt` has one username per line, with repeats. Who logged in the most?

```
sort logins.txt | uniq -c | sort -nr | head -n 5
```

1. `sort logins.txt` — group identical usernames together
2. `uniq -c` — count each adjacent group
3. `sort -nr` — sort numerically, highest first
4. `head -n 5` — show the top 5

Try doing that by hand in a GUI on a 100,000-line file!

### Summary

% TODO: review and refine section slides & summary
- Every command has `stdin`, `stdout`, and `stderr`
- Redirection (`>`, `>>`, `<`, `2>`) connects streams to files
- Pipes (`|`) connect one command's `stdout` to the next command's `stdin`
- Combining small filters (`grep`, `wc`, `sort`, `uniq`, `head`, `tail`, `cut`) lets you process huge text files quickly

### Group Work

% TODO: create server.log starter file in Codespaces repo and refine prompt
Using the sample server log (`server.log`) in your Codespace, work with a partner to write a single pipeline for each question:

- How many total lines contain the word `ERROR`?
- What are the last 5 `WARN` lines in the file?
- Save all lines containing `timeout` (case-insensitive) into a new file called `timeouts.txt`
- Bonus: Which IP address or user appears most often in `ERROR` lines?

## Control Flow

### Environment Variables

The shell stores configuration in **variables**. Put `$` in front to read a variable's value:

```
echo $HOME
echo $USER
echo $PATH
```

You can also define your own:
```
NAME="alice"
echo "Hello, $NAME"
```
(Watch out: no spaces around `=` in bash!)

### What is \texttt{\$PATH}?

When you type `ls`, how does the shell know where the `ls` program lives?

- `$PATH` is a colon-separated list of directories (e.g., `/usr/local/bin:/usr/bin:/bin`)
- The shell searches those directories in order for a matching executable
- Notice: the current directory `.` is **not** in `$PATH` (for security!)

That's why, when we compile an assembly program `hello` next week:
- `hello` $\rightarrow$ `command not found`
- `./hello` $\rightarrow$ works!

### Exit Codes

Every command returns a hidden integer **exit code** when it finishes:

- `0` means **success**
- Anything non-zero (`1`, `2`, `127`, ...) means **something went wrong**

You can inspect the last command's exit code with `echo $?`.

Chaining commands with exit codes:
- `cmd1 && cmd2` — run `cmd2` **only if** `cmd1` succeeded
- `cmd1 || cmd2` — run `cmd2` **only if** `cmd1` failed

### Wildcards (Globbing)

Before a command even runs, the shell expands wildcard patterns into matching filenames:

- `*` — matches zero or more characters (`*.txt`, `test_*`)
- `?` — matches any single character (`lab?.md`)

Example:
```
wc -l *.txt
```
The shell expands `*.txt` into `a.txt b.txt c.txt` and passes all three to `wc -l`.

### Loops

When you want to run the same command on many files, use a `for` loop:

```bash
for f in *.txt; do
    echo "Checking $f"
    grep -c "ERROR" "$f"
done
```

Notice the quotes around `"$f"` — they protect you if a filename contains spaces!

### Simple Shell Scripts

If you run a sequence of commands more than twice, put them in a file (e.g., `run_tests.sh`):

```bash
#!/bin/bash

for f in tests/*.in; do
    echo "Running $f..."
    ./myprog < "$f"
done
```

1. First line (`#!/bin/bash`) is the **shebang** — tells the OS which interpreter to use
2. Make it executable: `chmod +x run_tests.sh`
3. Run it: `./run_tests.sh`

### Summary

% TODO: review and refine section slides & summary
- Variables store text; `$PATH` tells the shell where to find commands (which is why local programs need `./`)
- Exit code `0` = success, non-zero = failure (`$?`, `&&`, `||`)
- Wildcards (`*`, `?`) match filenames automatically
- `for` loops and simple shell scripts automate repetitive tasks like running test suites

### Group Work

% TODO: review and refine group work exercise
Look at this short script and trace it **without running it first**:

```bash
#!/bin/bash
for f in test_*.in; do
    ./prog < "$f" > "$f.out" && echo "$f: OK" || echo "$f: FAIL"
done
```

With a partner, discuss:
- Suppose the directory contains `test_1.in`, `test_2.in`, and `notes.txt`. Which files does the loop process?
- What files get created?
- If `./prog` returns exit code `1` on `test_2.in`, what prints to the screen?
- Why did the author write `./prog` instead of `prog`?

## Remote Machines

### Working on a Machine You Can't Touch

Most of the world's computing happens on machines with no monitor, keyboard, or mouse attached:

- Cloud servers in a data center
- Lab servers across campus
- Single-board computers (like a Raspberry Pi)

When you connect to one, all you get is a **shell**.

### SSH: Secure Shell

`ssh` lets you open a terminal session on a remote computer over the network:

```
ssh alice@server.example.edu
```

- All traffic (your keystrokes and the output) is **encrypted**
- Authentication uses either a password or an **SSH key pair** (public/private key — callback to Chapter 1!)
- Once connected, every command you type runs on the **remote CPU** against the **remote filesystem**
- Type `exit` to close the connection and return to your local machine

### Copying Files: \texttt{scp} vs. \texttt{rsync}

How do you move files between your machine and a remote machine?

- **`scp`** (secure copy): simple, works like `cp` over SSH
  ```
  scp report.txt alice@server.example.edu:~/docs/
  ```
- **`rsync`** (remote sync): smarter and faster for directories or repeated transfers
  ```
  rsync -avz ./project/ alice@server.example.edu:~/project/
  ```
  - Only transfers files (and parts of files) that actually **changed**
  - Great for backups and keeping local/remote folders in sync

### Archiving with \texttt{tar}

Sometimes it's easier to bundle a whole directory into a single compressed file before transferring or backing it up:

- Create a compressed archive:
  ```
  tar -czf backup.tar.gz my_folder/
  ```
- Extract an archive:
  ```
  tar -xzf backup.tar.gz
  ```

(`c` = create, `x` = extract, `z` = gzip compress, `f` = filename)

### Quick Remote Health Checks

When you land on an unfamiliar Linux machine, a few commands orient you fast:

- `whoami` and `hostname` — who am I, and what machine am I on?
- `uname -a` — what OS and CPU architecture is this?
- `df -h` — how much disk space is left?
- `du -sh *` — which folders are eating all the disk space?

Try running these in your GitHub Codespace right now!

### Summary

% TODO: review and refine section slides & summary
- `ssh` gives you an encrypted shell on a remote machine; commands execute remotely
- `scp` copies files over SSH; `rsync` syncs directories efficiently by sending only changes
- `tar` bundles and compresses directories into a single archive
- Commands like `whoami`, `hostname`, `df -h`, and `du -sh` help you orient yourself on any bare Linux box

### Group Work

% TODO: review and refine discussion scenario
Scenario discussion (5–10 minutes):

Suppose you just spun up a brand-new Linux server in the cloud to host a class project. There is no browser, no GUI, and no AI assistant installed on it.

With your group, map out the commands you would use to:
1. Connect to the server and verify how much free disk space it has
2. Copy your local `project/` folder onto the server—and later update it after you edit 2 files
3. Check the last 20 lines of `app.log` for any `ERROR` messages
4. Why is `rsync` a better fit than `scp` in step 2?
