## Data Representation
- Positive Integers
    - Decimal, binary, conversions, arithmetic, overflow, hex?
- Negative Integers
    - Two's complement, subtraction
- Non-Integer Data
    - Fixed point, floating point, precision vs magnitude, representation errors, cancellation of significance
    - ASCII and unicode, sound, color, images, video, HTML, JSON, Thrift?
- Data Transformation
    - Hashing, checksums, compression, space-time complexity tradeoff, lossy vs lossless, encryption
## Logic Representation
- Logic Gates
    - Truth Tables, boolean logic, operators
    - Logic gates, functional completeness, multiple inputs/outputs
- Math Circuits
    - Addition, multiplication, comparison
- Control Circuits
    - Multiplexer, latch
## Computer Architecture
- Von Neumann Architecture
    - CPU, ALU, registers, memory, busses, IO
- Storage Hierarchy
    - Book storage hierarchy, caching, temporal locality, spatial locality, physical storage mechanisms
    - Latches / flip-flops. SRAM, cache, registers
    - Capacitors. Leaky. DRAM. Leaky. must be refreshed. Write by row (~kB)
    - Charge traps. SSDs. Write endurance. Write by page (~kB), erase by block (~MB)
    - Magnetic domains. HDD. Write by sector (~kB)
- The Execution cycle
    - Fetch, decode, execute, write, clock-driven execution
- Instruction-Level Parallelism
    - Pipelining, data hazard, register renaming, control hazard, branch prediction, eager execution, superpipelining, superscalar execution, VLIW, SIMD
- Bonus: Performance & Resiliency
    - Single-slide blurbs on some advanced topics for possible projects. Prefetching, write-back caching, hardware compression, block-level deduplication, log-structured filesystem, memory interleaving, storage alignment, cosmic rays, hardware failure, power failure, journaling, ECC, CRC, Hamming codes, checksums, copy on write, mirroring, RAID, XOR parity
## Linux Shell
- Intro: GUIs and LLMs are incredible tools, but sometimes you have to work on a system where they aren't yet installed or integrated. Getting comfortable in GitHub Codespaces.
- Filesystem & Navigation
    - Anatomy of a prompt, directory tree, absolute vs relative paths, hidden files, basic permissions (`chmod +x`), common commands (`pwd`, `ls`, `cd`, `mkdir`, `cp`, `mv`, `rm`, `cat`, `less`, `man`)
- Streams, Redirection & Piping
    - Unix philosophy, `stdin`/`stdout`/`stderr`, redirects (`>`, `>>`, `<`, `2>`), pipes (`|`), common filters (`grep`, `wc`, `sort`, `uniq`, `head`, `tail`, `cut`)
- Variables, Exit Codes & Loops
    - Environment variables (`$HOME`, `$PATH`, why `./prog` needs `./`), exit codes (`$?`, `&&`, `||`), globbing (`*.txt`), shebang & simple shell scripts, `for` loops and basic conditionals
- Remote Machines
    - `ssh` (local vs remote execution, keys conceptually), `scp` and `rsync` (incremental syncing), archiving (`tar`/`gzip`), checking remote system state (`whoami`, `hostname`, `df`, `du`)
## Assembly Programming
- Intro: remember von neuman arch
- Basic operations
    - ... ADD, SUB, AND, MUL, LSL... this is pretty awkward to test
- Loading and storing data
    - Stack vs heap
    - STR, LDR
- IO using printf and scanf
- Automated Testing
## Control Flow
- Conditionals
- Loops
- Functions
    - (`BL`, `RET`)
    - Stack frames
## OS Concepts
- Booting
- Processes
- Concurrency
- Parallelism
## Breadboards
- Resistors
    - Water analogy, series, parallel
    - breadboard! look at LED brightness
- Capacitors
    - Water analogy, low-pass filter, high-pass filter
    - breadboard! make filters
- Transistors
    - Water analogy, logic gates
    - breadboard! make logic gates
## Networking
- Intro: what is a router? Also other hardware
- Application Layer
- Transport Layer
- Internet Layer
- Link Layer


