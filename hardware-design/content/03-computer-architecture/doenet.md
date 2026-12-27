# Computer Architecture

## Hardware Components

### Exercise 1: Reading

Read Sections 5.1 and 5.2 from [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below.

*(Open response)*

### Exercise 2: Identifying Raspberry Pi Components

Open the black case to look at your Raspberry Pi. It should look similar to the picture below.

*[Image: Raspberry Pi board in case (`Pi Board in Case.jpeg`)]*

Note that heat sinks have been attached to the CPU, RAM and USB controller. The CPU has millions of transistors being driven at billions of operations per second, and funneling sufficient electrical power into such a small package generates significant heat. The heat sinks passively dissipate this heat, keeping the CPU chip from getting too hot and damaging its circuitry or losing efficiency.

Before the heat sinks were attached, your Raspberry Pi looked like the next image.

*[Image: Raspberry Pi Board without heat sinks (`Pi Board.jpeg`)]*

In the diagram below, several Raspberry Pi components are labeled for you to identify. As you identify these components, you are welcome to use Google to search for information on your Raspberry Pi. Searching “Raspberry Pi 4 Components” should give you a good start.

*[Image: Raspberry Pi board schematic diagram with labeled components (`Labeled Pi Board Diagram.png`)]*

What is component A?

- [ ] Central processing unit
- [ ] Ethernet port
- [x] General purpose input/output header
- [ ] Main memory (RAM)
- [ ] Power port
- [ ] Wireless card

What is the role of component A in the Raspberry Pi?

- [ ] Temporary storage for data that can be accessed directly by the CPU
- [ ] Executes program instructions
- [ ] Connects the Raspberry Pi to WiFi and/or Bluetooth
- [x] Can send and receive electrical signals for many different uses (e.g., custom electronics)
- [ ] Connecting Raspberry Pi to another device using an ethernet cable
- [ ] Providing the Raspberry Pi with power

What is component B?

- [ ] Central processing unit
- [ ] Ethernet port
- [ ] General purpose input/output header
- [ ] Main memory (RAM)
- [ ] Power port
- [x] Wireless card

What is the role of component B in the Raspberry Pi?

- [ ] Temporary storage for data that can be accessed directly by the CPU
- [ ] Executes program instructions
- [x] Connects the Raspberry Pi to WiFi and/or Bluetooth
- [ ] Can send and receive electrical signals for many different uses (e.g., custom electronics)
- [ ] Connecting Raspberry Pi to another device using an ethernet cable
- [ ] Providing the Raspberry Pi with power

What is component C?

- [x] Central processing unit
- [ ] Ethernet port
- [ ] General purpose input/output header
- [ ] Main memory (RAM)
- [ ] Power port
- [ ] Wireless card

What is the role of component C in the Raspberry Pi?

- [ ] Temporary storage for data that can be accessed directly by the CPU
- [x] Executes program instructions
- [ ] Connects the Raspberry Pi to WiFi and/or Bluetooth
- [ ] Can send and receive electrical signals for many different uses (e.g., custom electronics)
- [ ] Connecting Raspberry Pi to another device using an ethernet cable
- [ ] Providing the Raspberry Pi with power

What is component D?

- [ ] Central processing unit
- [ ] Ethernet port
- [ ] General purpose input/output header
- [x] Main memory (RAM)
- [ ] Power port
- [ ] Wireless card

What is the role of component D in the Raspberry Pi?

- [x] Temporary storage for data that can be accessed directly by the CPU
- [ ] Executes program instructions
- [ ] Connects the Raspberry Pi to WiFi and/or Bluetooth
- [ ] Can send and receive electrical signals for many different uses (e.g., custom electronics)
- [ ] Connecting Raspberry Pi to another device using an ethernet cable
- [ ] Providing the Raspberry Pi with power

What is component E?

- [ ] Central processing unit
- [x] Ethernet port
- [ ] General purpose input/output header
- [ ] Main memory (RAM)
- [ ] Power port
- [ ] Wireless card

What is the role of component E in the Raspberry Pi?

- [ ] Temporary storage for data that can be accessed directly by the CPU
- [ ] Executes program instructions
- [ ] Connects the Raspberry Pi to WiFi and/or Bluetooth
- [ ] Can send and receive electrical signals for many different uses (e.g., custom electronics)
- [x] Connecting Raspberry Pi to another device using an ethernet cable
- [ ] Providing the Raspberry Pi with power

What is component F?

- [ ] Central processing unit
- [ ] Ethernet port
- [ ] General purpose input/output header
- [ ] Main memory (RAM)
- [x] Power port
- [ ] Wireless card

What is the role of component F in the Raspberry Pi?

- [ ] Temporary storage for data that can be accessed directly by the CPU
- [ ] Executes program instructions
- [ ] Connects the Raspberry Pi to WiFi and/or Bluetooth
- [ ] Can send and receive electrical signals for many different uses (e.g., custom electronics)
- [ ] Connecting Raspberry Pi to another device using an ethernet cable
- [x] Providing the Raspberry Pi with power

## Executing an Instruction

### Exercise 1: Von Neumann Architecture Review

What is the role of the CPU in a computer? Select all.

- [ ] Store data and program instructions for the CPU
- [ ] Store operating system software
- [x] Interpret and process instructions
- [x] Perform arithmetic and logic operations

What is the role of main memory in a computer? Select all.

- [x] Store data and program instructions for the CPU
- [x] Store operating system software
- [ ] Interpret and process instructions
- [ ] Perform arithmetic and logic operations

What is the role of the control unit in a computer? Select all.

- [ ] Store data and program instructions for the CPU
- [ ] Store operating system software
- [x] Interpret and process instructions
- [ ] Perform arithmetic and logic operations

Where is the control unit located?

- [x] The CPU
- [ ] Main Memory
- [ ] Secondary Storage

What is the role of the processing unit in a computer? Select all.

- [ ] Store data and program instructions for the CPU
- [ ] Store operating system software
- [ ] Interpret and process instructions
- [x] Perform arithmetic and logic operations

Where is the processing unit located?

- [x] The CPU
- [ ] Main Memory
- [ ] Secondary Storage

Where are the registers in a computer located?

- [x] The CPU
- [ ] Main Memory
- [ ] Secondary Storage

More specifically, where are the general purpose registers in a computer located?

- [ ] The Arithmetic and Logic Unit
- [ ] The Control Unit
- [x] The Processing Unit
- [ ] The Memory Unit

Where are the special registers registers `pc` and `ir` in a computer located?

- [ ] The Arithmetic and Logic Unit
- [x] The Control Unit
- [ ] The Processing Unit
- [ ] The Memory Unit

What is the role of the ALU in the CPU?

- [x] Perform arithmetic and logic operations
- [ ] Store program data
- [ ] Manage Instruction execution
- [ ] Drive circuitry to execute instructions

What is the role of general purpose registers in the CPU?

- [ ] Perform arithmetic and logic operations
- [x] Store program data
- [ ] Manage Instruction execution
- [ ] Drive circuitry to execute instructions

What is the role of control circuitry in the CPU?

- [ ] Perform arithmetic and logic operations
- [ ] Store program data
- [x] Manage Instruction execution
- [ ] Drive circuitry to execute instructions

### Exercise 2: Execution Steps

What happens in the **fetch** stage of executing an instruction? Select all.

- [x] The address of the next instruction is sent on the address bus from the control unit to the memory unit.
- [x] The READ command is sent on the control bus from the control unit to the memory unit.
- [x] The next instruction is sent on the data bus from the memory unit to the control unit.
- [x] The address in `pc` is incremented to point to the next instruction.
- [ ] The control unit determines the operation and the location of the operands from the instruction.
- [ ] The control unit tells the processing unit what operation to perform.
- [ ] The control unit sends the operands to the processing unit.
- [ ] The arithmetic logic unit performs the instruction operation on the instruction data operands.
- [ ] The result is sent on the data bus from the control unit to memory.
- [ ] The address to store the result is sent on the address bus from the control unit to memory.
- [ ] The WRITE command is sent on the control bus from the control unit to the memory unit.
- [ ] The memory unit writes the result value to memory at the given address.

What happens in the **decode** stage of executing an instruction? Select all.

- [ ] The address of the next instruction is sent on the address bus from the control unit to the memory unit.
- [ ] The READ command is sent on the control bus from the control unit to the memory unit.
- [ ] The next instruction is sent on the data bus from the memory unit to the control unit.
- [ ] The address in `pc` is incremented to point to the next instruction.
- [x] The control unit determines the operation and the location of the operands from the instruction.
- [x] The control unit tells the processing unit what operation to perform.
- [x] The control unit sends the operands to the processing unit.
- [ ] The arithmetic logic unit performs the instruction operation on the instruction data operands.
- [ ] The result is sent on the data bus from the control unit to memory.
- [ ] The address to store the result is sent on the address bus from the control unit to memory.
- [ ] The WRITE command is sent on the control bus from the control unit to the memory unit.
- [ ] The memory unit writes the result value to memory at the given address.

What happens in the **execute** stage of executing an instruction? Select all.

- [ ] The address of the next instruction is sent on the address bus from the control unit to the memory unit.
- [ ] The READ command is sent on the control bus from the control unit to the memory unit.
- [ ] The next instruction is sent on the data bus from the memory unit to the control unit.
- [ ] The address in `pc` is incremented to point to the next instruction.
- [ ] The control unit determines the operation and the location of the operands from the instruction.
- [ ] The control unit tells the processing unit what operation to perform.
- [ ] The control unit sends the operands to the processing unit.
- [x] The arithmetic logic unit performs the instruction operation on the instruction data operands.
- [ ] The result is sent on the data bus from the control unit to memory.
- [ ] The address to store the result is sent on the address bus from the control unit to memory.
- [ ] The WRITE command is sent on the control bus from the control unit to the memory unit.
- [ ] The memory unit writes the result value to memory at the given address.

What happens in the **store** stage of executing an instruction? Select all.

- [ ] The address of the next instruction is sent on the address bus from the control unit to the memory unit.
- [ ] The READ command is sent on the control bus from the control unit to the memory unit.
- [ ] The next instruction is sent on the data bus from the memory unit to the control unit.
- [ ] The address in `pc` is incremented to point to the next instruction.
- [ ] The control unit determines the operation and the location of the operands from the instruction.
- [ ] The control unit tells the processing unit what operation to perform.
- [ ] The control unit sends the operands to the processing unit.
- [ ] The arithmetic logic unit performs the instruction operation on the instruction data operands.
- [x] The result is sent on the data bus from the control unit to memory.
- [x] The address to store the result is sent on the address bus from the control unit to memory.
- [x] The WRITE command is sent on the control bus from the control unit to the memory unit.
- [x] The memory unit writes the result value to memory at the given address.

## Clock-Driven Execution

### Exercise 1

What is the role of the clock in the CPU?

- [ ] Perform arithmetic and logic operations
- [ ] Store program data
- [ ] Manage Instruction execution
- [x] Drive circuitry to execute instructions

### Exercise 2

What is the relationship between the clock cycle time (in nanoseconds) and the clock rate (in GHz)?

- [x] $\textrm{clock cycle time} = \frac{1}{\textrm{clock rate}}$
- [ ] $\textrm{clock cycle time} = \textrm{clock rate}$
- [ ] $\textrm{clock cycle time} = - \textrm{clock rate}$
- [ ] $\textrm{clock cycle time} = (\textrm{clock rate})^2$

### Exercise 3

If the clock speed is 2 GHz, how many clock ticks occur per second?

- [x] 2,000,000,000
- [ ] 1,000,000,000
- [ ] 500,000,000
- [ ] 2,000,000

### Exercise 4

If the clock cycle time is 2 nanoseconds, what is the clock rate?

- [ ] 2,000,000,000
- [ ] 1,000,000,000
- [x] 500,000,000
- [ ] 1,000,000

### Exercise 5

Assuming a four-stage instruction and a 2 nanosecond clock cycle time, how long does it take for an instruction to complete?

- [ ] 2 nanoseconds
- [x] 8 nanoseconds
- [ ] 0.5 nanosecond
- [ ] 4 nanoseconds

### Exercise 6: Raspberry Pi CPU and Clock

In this section, you will investigate the CPU of your Raspberry Pi.

In the terminal on your Raspberry Pi, enter the following command.

```
lscpu
```

You should see information on the architecture of your Raspberry Pi. Use this information to answer the following questions.

What is listed as the Architecture?

- [ ] armv7l
- [ ] x86_64
- [ ] amd64
- [x] aarch64

What is listed for CPU max MHz? ____

What is listed for CPU min MHz? ____

Convert the CPU max MHz to GHz. ____

Using the CPU max MHz, how many ticks per second does your Raspberry Pi's CPU clock have? ____

How long does one clock cycle take on your Raspberry Pi? Give your answer in nanoseconds. ____

Using the CPU max MHz, how long would it take your Raspberry Pi to execute one instruction? Give your answer in nanoseconds. ____

## Memory Hierarchy

### Exercise 1: Textbook Reading

Read Sections 11.1 through 11.4 from [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below.

*(Open response)*

### Exercise 2: Vocabulary Review

What is a register?

- [x] Small, fast storage in the CPU for data and instructions being processed
- [ ] Temporary storage in the CPU for frequently accessed data
- [ ] Temporary storage for data and instructions for the CPU
- [ ] Storage in the computer that retains data when the computer is off, without relying on moving parts
- [ ] Storage in the computer that retains data when the computer is off, using spinning magnetic disks
- [ ] Storage that is accessed through a network connection

What is a cache?

- [ ] Small, fast storage in the CPU for data and instructions being processed
- [x] Temporary storage in the CPU for frequently accessed data
- [ ] Temporary storage for data and instructions for the CPU
- [ ] Storage in the computer that retains data when the computer is off, without relying on moving parts
- [ ] Storage in the computer that retains data when the computer is off, using spinning magnetic disks
- [ ] Storage that is accessed through a network connection

What is main memory?

- [ ] Small, fast storage in the CPU for data and instructions being processed
- [ ] Temporary storage in the CPU for frequently accessed data
- [x] Temporary storage for data and instructions for the CPU
- [ ] Storage in the computer that retains data when the computer is off, without relying on moving parts
- [ ] Storage in the computer that retains data when the computer is off, using spinning magnetic disks
- [ ] Storage that is accessed through a network connection

What is flash disk (or SSD)?

- [ ] Small, fast storage in the CPU for data and instructions being processed
- [ ] Temporary storage in the CPU for frequently accessed data
- [ ] Temporary storage for data and instructions for the CPU
- [x] Storage in the computer that retains data when the computer is off, without relying on moving parts
- [ ] Storage in the computer that retains data when the computer is off, using spinning magnetic disks
- [ ] Storage that is accessed through a network connection

What is traditional disk (or HDD)?

- [ ] Small, fast storage in the CPU for data and instructions being processed
- [ ] Temporary storage in the CPU for frequently accessed data
- [ ] Temporary storage for data and instructions for the CPU
- [ ] Storage in the computer that retains data when the computer is off, without relying on moving parts
- [x] Storage in the computer that retains data when the computer is off, using spinning magnetic disks
- [ ] Storage that is accessed through a network connection

What is remote secondary storage?

- [ ] Small, fast storage in the CPU for data and instructions being processed
- [ ] Temporary storage in the CPU for frequently accessed data
- [ ] Temporary storage for data and instructions for the CPU
- [ ] Storage in the computer that retains data when the computer is off, without relying on moving parts
- [ ] Storage in the computer that retains data when the computer is off, using spinning magnetic disks
- [x] Storage that is accessed through a network connection

Of the six types of memory listed, which are considered primary storage?

- [x] Registers
- [x] Caches
- [x] Main Memory
- [ ] Flash Disk
- [ ] Traditional Disk
- [ ] Remote Secondary Storage

Of the six types of memory listed, which are considered secondary storage?

- [ ] Registers
- [ ] Caches
- [ ] Main Memory
- [x] Flash Disk
- [x] Traditional Disk
- [x] Remote Secondary Storage

What are the differences between primary and secondary storage?

- [x] Primary storage has faster access than secondary storage
- [ ] Secondary storage has faster access than primary storage
- [x] Primary storage has higher cost than secondary storage
- [ ] Secondary storage has higher cost than primary storage
- [ ] Primary storage typically has larger capacity than secondary storage
- [x] Secondary storage typically has larger capacity than primary storage
- [x] Primary storage can be directly accessed by the CPU, while secondary storage cannot.
- [ ] Secondary storage can be directly accessed by the CPU, while primary storage cannot.

Of the six types of memory listed, which are located in the CPU?

- [x] Registers
- [x] Caches
- [ ] Main Memory
- [ ] Flash Disk
- [ ] Traditional Disk
- [ ] Remote Secondary Storage

Of the six types of memory listed, which are located in the computer (for example, think of your laptop)?

- [x] Registers
- [x] Caches
- [x] Main Memory
- [x] Flash Disk
- [x] Traditional Disk
- [ ] Remote Secondary Storage

Of the six types of memory listed, which is fastest to access?

- [x] Registers
- [ ] Caches
- [ ] Main Memory
- [ ] Flash Disk
- [ ] Traditional Disk
- [ ] Remote Secondary Storage

Of the six types of memory listed, which is slowest to access?

- [ ] Registers
- [ ] Caches
- [ ] Main Memory
- [ ] Flash Disk
- [ ] Traditional Disk
- [x] Remote Secondary Storage

In what way is random access memory (RAM) "random"?

- [x] The time to access data is independent of the data's location
- [ ] Data is distributed at random across the device, ensuring a uniform distribution
- [ ] A pseudo-random number generator is used to ensure efficient access to data
- [ ] RAM is able to generate pseudo-random numbers as needed by a program

The next two questions assume the following approximate relationships between the number of clock cycles required to access data stored in each type of memory:

| Type of Memory | Registers | Caches | Main Memory | Flash Disk | Traditional Disk |
| --- | --- | --- | --- | --- | --- |
| Number of cycles to access data | 1 | ~10 | ~100 | ~1,000,000 | ~10,000,000 |

Suppose we have a program whose runtime is primarily determined by the time taken accessing and modifying stored data. If the program takes 1 minute to run using only caches for storage, how long would it take to run if it was modified to only use main memory for storage? ____ minutes

Suppose we have a program whose runtime is primarily determined by the time taken accessing and modifying stored data. If the program takes 2 minute to run using only main memory for storage, how long would it take to run if it was modified to only use traditional disk for storage? ____ minutes

What is the capacity of a storage device?

- [x] The amount of data a device can store
- [ ] The amount of time it takes a device to perform a data retrieval operation
- [ ] The amount of data that can be moved between the device and main memory over some time interval

What are typical units for capacity?

- [x] Bytes
- [ ] Milliseconds
- [ ] Bytes per second

What is the latency of a storage device?

- [ ] The amount of data a device can store
- [x] The amount of time it takes a device to perform a data retrieval operation
- [ ] The amount of data that can be moved between the device and main memory over some time interval

What are typical units for latency?

- [ ] Bytes
- [x] Milliseconds
- [ ] Bytes per second

What is the transfer rate of a storage device?

- [ ] The amount of data a device can store
- [ ] The amount of time it takes a device to perform a data retrieval operation
- [x] The amount of data that can be moved between the device and main memory over some time interval

What are typical units for transfer rate?

- [ ] Bytes
- [ ] Milliseconds
- [x] Bytes per second

Which of the following are true about static RAM (SRAM)?

- [x] Data is stored in small electrical circuits
- [x] Used to build registers
- [x] Used to build caches
- [x] Fastest type of memory
- [x] Located in the CPU
- [x] Most expensive type of memory in terms of cost to build, power consumption, and space requirements
- [ ] Data is stored in capacitors
- [ ] Used to implement main memory
- [ ] Connected to CPU via the memory bus
- [ ] Latency and transfer rates are affected by the von Neumann bottleneck

Which of the following are true about dynamic RAM (DRAM)?

- [ ] Data is stored in small electrical circuits
- [ ] Used to build registers
- [ ] Used to build caches
- [ ] Fastest type of memory
- [ ] Located in the CPU
- [ ] Most expensive type of memory in terms of cost to build, power consumption, and space requirements
- [x] Data is stored in capacitors
- [x] Used to implement main memory
- [x] Connected to CPU via the memory bus
- [x] Latency and transfer rates are affected by the von Neumann bottleneck

### Exercise 3: Caching

Where is a cache located?

- [x] In the CPU
- [ ] In the ALU
- [ ] In main memory
- [ ] In secondary storage

Which of the following are true about accessing data in a cache? Select all.

- [x] Accessing data in a cache is faster than accessing data in main memory
- [ ] Accessing data in a cache is slower than accessing data in main memory
- [x] Accessing data in a cache is faster than accessing data in secondary storage
- [ ] Accessing data in a cache is slower than accessing data in secondary storage
- [ ] Accessing data in a cache is faster than accessing data in a register
- [x] Accessing data in a cache is slower than accessing data in a register

What is a cache hit?

- [x] When the CPU accesses data that is already in the cache
- [ ] When the CPU accesses data that is not in the cache
- [ ] When the CPU attempts to access data in the cache, but different data is in its location
- [ ] When the CPU accesses data in a register that matches data in the cache

What is a cache miss?

- [ ] When the CPU accesses data that is already in the cache
- [x] When the CPU accesses data that is not in the cache
- [ ] When the CPU attempts to access data in the cache, but different data is in its location
- [ ] When the CPU accesses data in a register that does not match any data in the cache

What is a cache eviction?

- [x] When data is removed from the cache to make room for new data being loaded in
- [ ] When data from the cache is copied into registers
- [ ] When data from the cache is copied into main memory
- [ ] When data from the cache is deleted as the computer is powered off

The next three questions refer to direct-mapped caches.

Which of the following are included in a cache line? Select all.

- [x] A cache block
- [x] Metadata
- [ ] A cache register
- [ ] Local variable names

Which of the following are true about cache blocks? Select all.

- [x] Store chunks of program data
- [x] Typical block size ranges from 16 to 64 bytes
- [x] Store data from a single memory address
- [ ] Larger block sizes always result in better performance
- [ ] Smaller block sizes always result in better performance

Which of the following are true about metadata in a cache line? Select all.

- [x] Store information about the cache block
- [x] Identifies where in memory the cache block's data came from
- [ ] Contains program data
- [ ] Includes the size of the cache block

### Exercise 4: Locality

How does locality improve a system's performance?

- [x] Move data that a program is using into storage closer to the CPU (in the memory hierarchy)
- [ ] Organize similar types of data to be close to each other
- [ ] Move all program data into CPU registers for fast computation
- [ ] Use addresses in main memory that are closest to the CPU

What is meant by temporal locality?

- [x] Programs tend to access the same data repeatedly
- [ ] Programs tend to access data near other accessed data
- [ ] Programs tend to iterate through all data in a storage device
- [ ] Programs tend to access data closest to the CPU

What is meant by spacial locality?

- [ ] Programs tend to access the same data repeatedly
- [x] Programs tend to access data near other accessed data
- [ ] Programs tend to iterate through all data in a storage device
- [ ] Programs tend to access data closest to the CPU

The textbook gives two example C functions for iterating through a matrix. Here, we've modified them to print each entry of the matrix instead of averaging them.

```
void printMat_v1(int **mat, int n) {
    int i, j, total = 0;
    for (i = 0; i < n; i++) {
        for (j = 0; j < n; j++) {
            // Note indexing: [i][j]
            printf("%d ", mat[i][j]);
        }
    }
    return;
}
```

and

```
void printMat_v2(int **mat, int n) {
    int i, j, total = 0;
    for (i = 0; i < n; i++) {
        for (j = 0; j < n; j++) {
            // Note indexing: [j][i]
            printf("%d ", mat[j][i]);
        }
    }
    return;
}
```

Consider the following matrix:

$$\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{bmatrix}$$

In what order are the matrix entries printed by `printMat_v1`? List them in order, separated by commas. ____

In what order are the matrix entries printed by `printMat_v2`? List them in order, separated by commas. ____

The matrix above with three rows and three columns would be stored in consecutive memory with the first row, followed by the second row, followed by the third row, as below.

In memory:

**Main Memory**

| Address | Value |
| --- | --- |
| `001c` | `1` |
| `0020` | `2` |
| `0024` | `3` |
| `0028` | `4` |
| `002c` | `5` |
| `0030` | `6` |
| `0034` | `7` |
| `0038` | `8` |
| `003c` | `9` |

In what order are the **addresses** for matrix entries visited by `printMat_v1`? List the addresses in order, separated by commas. ____

In what order are the **addresses** for matrix entries visited by `printMat_v2`? List the addresses in order, separated by commas. ____

This demonstrates why the function `printMat_v1` will execute more quickly than `printMat_v2`; `printMat_v1` accesses consecutive memory locations, while `printMat_v2` skips around between memory locations. How is this difference best described?

- [x] A difference in spatial locality
- [ ] A difference in temporal locality

## Pipelining & Hazards

### Exercise 1: Pipelining

How many clock cycles does it take to execute one instruction? ____

If one instruction completes before the next one starts, how many clock cycles does it take to execute two instructions? ____

If one instruction completes before the next one starts, how many clock cycles does it take to execute 100 instructions? ____

Using pipelining, how many clock cycles does it take to execute two instructions? ____

Using pipelining, how many clock cycles does it take to execute three instructions? ____

Using pipelining, how many clock cycles does it take to execute four instructions? ____

Using pipelining, how many clock cycles does it take to execute 100 instructions? ____

Using pipelining, how many clock cycles does it take to execute $N$ instructions? Write your answer in terms of $N$. ____

### Exercise 2: Hazards

Read Section 5.8 from the course textbook, [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below. **Don't worry about the fifth execution stage (M). FDEW is good enough for our purposes.**

*(Open response)*

What is a pipeline stall?

- [x] When an instruction needs to wait for another to finish before it can proceed
- [ ] When two instructions are started simultaneously
- [ ] When two instructions complete simultaneously
- [ ] When an instruction requires multiple clock cycles to complete a single stage
- [ ] When an instruction is waiting for user input to proceed

What is a data hazard?

- [x] When two instructions executing simultaneously use the same data
- [ ] When an instruction corrupts data
- [ ] When incorrect data is used in an instruction
- [ ] When an instruction isn't clear about what data to use

What is a control hazard?

- [x] When a program needs to wait for the result of a previous instruction to determine which instruction to execute next
- [ ] When AI seizes control of the execution of the program
- [ ] When two control units are trying to execute instructions simultaneously
- [ ] When the same block of memory is accessed by two different instructions at the same time.

Which of the following strategies can help address data hazards? Select all.

- [x] A pipeline bubble
- [x] operand forwarding
- [x] pipeline stall
- [ ] branch prediction
- [ ] eager execution

Which of the following strategies can help address control hazards? Select all.

- [ ] A pipeline bubble
- [ ] operand forwarding
- [x] pipeline stall
- [x] branch prediction
- [x] eager execution

## Coding Work

**HEADS UP!** Submit this assignment via csgit

### Exercise 1: Setup

- Download files `cache_test_v1.c` and `cache_test_v2.c` from Moodle onto your laptop
- Log into your Pi as your personal user (not the root user `pi`)
- Create a directory for this assignment within the class repo: `mkdir ~/HD/instructions-on-hardware`
- Navigate to the new directory: `cd ~/HD/instructions-on-hardware`
- Copy those files from your laptop to your new directory. You should be able to drag and drop into the file explorer pane
- Create a markdown file to hold your results and commentary: `code discussion.md`

### Exercise 2: Textbook Cache Test

In this exercise we'll be comparing two programs performing math on 2D arrays. These are very similar to the example code in textbook chapter 11.

- Look at the code for v1 and v2. Based on what you've learned about caching, which do you expect to run faster? Why? Put your response in `discussion.md`
- Compile v1: `gcc cache_test_v1.c -o cache_test_v1`
- Run it using a matrix with size 10k x 10k: `./cache_test_v1 10000`
- Add the output to `discussion.md`. Make sure to label it clearly
- Do the same for v2
- Do your results match your expectation? Discuss
- Add, commit, and push your work to csgit. See coding setup for syntax

### Exercise 3: Install Valgrind

[Valgrind](https://valgrind.org/docs/manual/quick-start.html) is a tool for cache and memory analysis. Developers use it to find inefficiencies in their code

- Log into your Pi and navigate to the directory for this assignment
- Check your internet connection: `ping google.com`
  (then ctrl-C to kill it)
- Move to your home directory: `cd ~`
  (we don't want to upload valgrind to csgit)
- Download the source: `wget https://sourceware.org/pub/valgrind/valgrind-3.24.0.tar.bz2`
- Decompress the source files: `tar xvf valgrind-3.24.0.tar.bz2`
- Navigate into the new valgrind directory (hint: use `ls` to figure out the name)
- Configure valgrind: `./configure`
- Compile valgrind: `make`
  Note: this may take 10+ minutes! Take a break. Move your body. Drink some water.
- Install valgrind: `sudo make install`
- Navigate back to your assignment directory
- Confirm that valgrind is installed: `valgrind --version`
- Copy-paste the response into `discussion.md`

### Exercise 4: Cache Analysis with Valgrind

Now, you'll use valgrind to simulate the cache for each version of your matrix functions from above.

- Perform a cache analysis on v1. Put it in your discussion. Make sure to label it clearly.

  ```
  valgrind --tool=cachegrind --cache-sim=yes ./cache_test_v1 1000
  ```
- Do the same for v2
- How many data cache reads are performed by v1? By v2? How do they compare? Add this to your discussion. Hint: check textbook section 11.5.2 for help interpreting the output
- How many D1 cache read misses occur for v1 and v2? How do they compare?
- How many LL cache misses?
- How do cache misses relate to the runtime of each? Does this match your explanations? Discuss
