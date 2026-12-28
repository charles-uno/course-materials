## 1. Data Representation
- Positive Integers
    - Decimal, binary, conversions, arithmetic, overflow, hexadecimal
- Negative Integers
    - Two's complement, subtraction
- Non-Integer Data
    - Fixed point, floating point, precision vs magnitude, representation errors
    - ASCII and Unicode, color, images, sound, serialized data (HTML, JSON)
- Data Transformation
    - Compression (lossy vs lossless), encryption, hashing, checksums

## 2. Logic Circuits
- Logic Gates
    - Truth tables, boolean logic, operators, functional completeness
- Math Circuits
    - Addition, multiplication, comparison
- Control Circuits
    - Multiplexer, latch

## 3. Breadboards
- Resistors
    - Water analogy, series, parallel, LED brightness
- Capacitors
    - Water analogy, low-pass and high-pass filters
- Transistors
    - Water analogy, building logic gates
- Gates
    - Wiring logic circuits on a breadboard

## 4. Computer Architecture
- Von Neumann Architecture
    - CPU, ALU, registers, memory, busses, IO
- Storage Hierarchy
    - Caching, temporal & spatial locality, SRAM, DRAM, SSDs, HDDs
- The Execution Cycle
    - Fetch, decode, execute, write, clock-driven execution
- Instruction-Level Parallelism
    - Pipelining, hazards, branch prediction, superscalar, SIMD
- Bonus: Performance & Resiliency
    - Prefetching, write-back caching, ECC, RAID, journaling, copy-on-write, failure modes

## 5. Linux Shell
- Intro: GUIs and LLMs are incredible tools, but sometimes you have to work on a system where they aren't yet installed or integrated. Getting comfortable in GitHub Codespaces.
- Filesystem & Navigation
    - Anatomy of a prompt, directory tree, absolute vs relative paths, hidden files, basic permissions (`chmod +x`), common commands (`pwd`, `ls`, `cd`, `mkdir`, `cp`, `mv`, `rm`, `cat`, `less`, `man`)
- Streams, Redirection & Piping
    - Unix philosophy, `stdin`/`stdout`/`stderr`, redirects (`>`, `>>`, `<`, `2>`), pipes (`|`), common filters (`grep`, `wc`, `sort`, `uniq`, `head`, `tail`, `cut`)
- Variables, Exit Codes & Loops
    - Environment variables (`$HOME`, `$PATH`, why `./prog` needs `./`), exit codes (`$?`, `&&`, `||`), globbing (`*.txt`), shebang & simple shell scripts, `for` loops and basic conditionals
- Remote Machines
    - `ssh` (local vs remote execution, keys conceptually), `scp` and `rsync` (incremental syncing), archiving (`tar`/`gzip`), checking remote system state (`whoami`, `hostname`, `df`, `du`)

## 6. Assembly & Program Execution
- Basic Operations & Registers
    - Von Neumann callback, reading assembly, ALU ops (`ADD`, `SUB`, `AND`, `MUL`, `LSL`)
- Memory & Data
    - Stack vs heap, loading and storing (`LDR`, `STR`), `printf` and `scanf`
- Control Flow
    - Conditionals, comparisons, branches, loops
- Functions & Stack Frames
    - Calling conventions (`BL`, `RET`), stack frames, automated testing

## 7. OS Concepts
- The Kernel & Virtual Memory
    - Booting, kernel vs user space, system calls, virtual memory intuition
- Processes
    - Process lifecycle, scheduling, isolation
- Concurrency & Parallelism
    - Threads, shared state, race conditions, locks, multi-core execution
- Virtualization & Containers
    - Virtual machines & hypervisors vs containers (namespaces/cgroups), Docker hands-on (pulling back the curtain on GitHub Codespaces)

## 8. Networking
- Network Hardware & Topology
    - What is a router? Switches, NICs, packets, LAN vs WAN
- Link & Internet Layers
    - MAC addresses, IP addresses, routing, subnetting intuition
- Transport Layer
    - TCP vs UDP, ports, reliability, congestion
- Application Layer
    - DNS, HTTP, TLS, how apps talk over sockets

## 9. System Design
- Scaling & Load Balancing
    - Clients, servers, APIs, vertical vs horizontal scaling, stateless services, load balancers
- Storage & Caching at Scale
    - Databases, replication, sharding, caches & CDNs (callback to Storage Hierarchy)
- Reliability & Asynchrony
    - Message queues, retries, redundancy, fault tolerance, single points of failure
- Case Study: Anatomy of a Request
    - Tracing a real web application end-to-end from bits to packets to distributed services
