# Assembly Programming

## Reading for Next Class

Read Sections 1.1 through 1.3 from [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually.

*(Open response)*

## Assembly Commands

From the options below, select the correct syntax for storing the value 1 in register 0.

- [ ] `mov 1, x0`
- [ ] `mv x0, 1`
- [ ] `mv 1, x0`
- [x] `mov x0, 1`

From the options below, select the correct syntax for copying the value from register 2 to register 1

- [x] `mov x1, x2`
- [ ] `mov x2, x1`
- [ ] `cp x1, x2`
- [ ] `cp x2, x1`

From the options below, select the correct syntax for adding the values in registers 0 and 1, and storing the result in register 2

- [ ] `mov x2, x0+x1`
- [ ] `add x0, x1, x2`
- [x] `add x2, x1, x0`
- [ ] `str x0+x1, x2`

From the options below, select the correct syntax for incrementing the value in register 0 by 1

- [x] `add x0, x0, 1`
- [ ] `inc x0`
- [ ] `x0++`
- [ ] `str x0++`

From the options below, select the correct syntax for subtracting the value in register 2 from the value in register 1, and storing the result in register 1.

- [ ] `sub x1, x2`
- [x] `sub x1, x2, x1`
- [ ] `str x2, x2-x1`
- [ ] `str x2-x1, x2`

From the options below, select the correct syntax for multiplying the value in register 0 by itself, and storing the result in register 1.

- [ ] `sqr x1, x0`
- [x] `mul x1, x0, x0`
- [ ] `str x1, x0*x0`
- [ ] `str x1, x0^2`

## Basic Assembly Program

Consider the following assembly program (with line numbers).

```
1:    .global _start
2:    _start:
3:        mov  x0, 4
4:        mov  x1, 8
5:        mov  x2, x0
6:        add  x0, x0, 2
7:        add  x1, x0, x0
8:        add  x2, x0, x1
9:        sub  x2, x2, 1
10:       sub  x0, x2, x0
11:       mov  x0, 3
12:       mov  x1, 2
13:       mul  x2, x0, x1
14:       mul  x2, x2, x2
```

**Registers**

| Register | Value |
| --- | --- |
| `x0` | `00000000` |
| `x1` | `00000000` |
| `x2` | `00000000` |
| `x3` | `00000000` |

**Note: the data in registers should always be represented as an 8-digit (32 bit) hexadecimal number (without the prefix `0x`).** Feel free to use an online converter calculator as needed.

Update the diagram above to show the state of the registers after running the program **through line 5**.

Update the diagram above to show the state of the registers after running the program **through line 8**.

Update the diagram above to show the state of the registers after running the program **through line 10**.

Update the diagram above to show the state of the registers after running the program **through line 12**.

Update the diagram above to show the state of the registers after running the program **through line 14**.

## More Assembly Commands

From the options below, select the correct syntax for declaring a global variable called `a`, and assigning it value 1.

- [ ] `int a, 1`
- [x] `a: .word 1`
- [ ] `a: .number 1`
- [ ] `a: .int 1`

From the options below, select the correct meaning of the line `.section data`

- [x] Marking the section of global variables
- [ ] Marking the section of global constants
- [ ] Marking the section of local variables
- [ ] Marking the section of local constants

From the options below, select the correct meaning of the line `.section rodata`

- [ ] Marking the section of global variables
- [x] Marking the section of global constants
- [ ] Marking the section of local variables
- [ ] Marking the section of local constants

From the options below, select the correct syntax for copying address of the variable `a` into register 0.

- [ ] `str x0, a`
- [ ] `str x0, =a`
- [ ] `ldr x0, &a`
- [x] `ldr x0, =a`

From the options below, select the correct syntax for finding the value in the address held by register 1, and copying that value into register 0.

- [ ] `ldr x0, x1`
- [x] `ldr x0, [x1]`
- [ ] `ldr x0, &x1`
- [ ] `ldr x0, =x1`

From the options below, select the correct syntax for taking the value in register 1, and storing that value at the address held by register 0.

- [ ] `str x0, &x1`
- [ ] `str x1, &x0`
- [x] `str x1, [x0]`
- [ ] `str [x1], x0`

## Global Constants and Variables in Assembly

Consider the following assembly program (with line numbers).

```
1:    .section	.data
2:    x:	.word	5
3:    y:	.word	3
4:
5:    .section	.rodata
6:    one:	.word	1
7:
8:    .text
9:    .global _start
10:   _start:
11:       ldr	x0, =x
12:       ldr	x1, [x0]
13:       ldr	x0, =y
14:       ldr	x2, [x0]
15:       add	x1, x1, x2
16:       str	x1, [x0]
17:       ldr	x0, =one
18:       ldr	x1, [x0]
```

**Registers**

| Register | Value |
| --- | --- |
| `x0` | `00000000` |
| `x1` | `00000000` |
| `x2` | `00000000` |
| `x3` | `00000000` |

**Main Memory**

| Address | Value |
| --- | --- |
| `00000020` | `00000000` |
| `00000024` | `00000000` |
| `00000028` | `00000001` |
| `0000002c` | `00000005` |
| `00000030` | `00000003` |
| `00000034` | `00000000` |
| `00000038` | `00000000` |
| `0000003c` | `00000000` |

**Note: the data in registers and memory, as well as addresses, will be represented as an 8-digit (32 bit) hexadecimal number (without the prefix 0x).** Feel free to use an online converter calculator as needed.

The diagram above shows the state of the registers and memory after the program has been compiled, and **before line 11 has executed**.

Based on the diagram, what is the address of the global variable `x`? ____

Based on the diagram, what is the address of the global variable `y`? ____

Based on the diagram, what is the address of the global constant `one`? ____

Update the diagram above to show the state of the registers and memory after running the program **through line 12**.

Update the diagram above to show the state of the registers and memory after running the program **through line 14**.

Update the diagram above to show the state of the registers and memory after running the program **through line 15**.

Update the diagram above to show the state of the registers and memory after running the program **through line 16**.

Update the diagram above to show the state of the registers and memory after running the program **through line 18**.

The ARM Tutorial [here](http://computerscience.chemeketa.edu/armTutorial/index.html) will be helpful as you work through this lab. Sections 5.5, 6.3, 6.4, and 6.5 are relevant to this lab. Because we are jumping around to different sections in the tutorial, you probably won't understand everything, and that's fine.

## Coding Exercises

You will turn in some parts of this work via csgit, other parts as a PDF via Moodle.

When working on the Pi, make sure you are logged in as the appropriate user

Create a new directory to hold all your work for this assignment:

```
mkdir ~/HD/assembly-globals
cd ~/HD/assembly-globals

```

Create a Markdown file. Include relevant discussion and output there:

```
code discussion.md

```

### Exercise 1: From C to Assembly

Create a new file `example.c` with the following contents:

```
#include <stdio.h>

  int a = 4;
  int b = 7;

  const int c = 12;

  int main() {
      printf("a is %d.\n", a);
      printf("b is %d.\n", b);
      printf("c is %d.\n", c);
      return 0;
  }

```

Compile the code to an executable. Run it. Make sure it works.

```
gcc example1.s
./a.out
```

Compile the code again. This time, stop halfway. We want to see the Assembly code:

```
gcc -c -S example.c
```

This should produce a file `example.s`

Print the C code and the Assembly code **side by side on the same piece of paper**. See screenshot below for one way to do so:

*[Image: screenshot of printing two pages side by side on the same piece of paper (`side-by-side.png`)]*

Now draw a line connecting each of the following elements from the C code to the corresponding element in the Assembly code. Make sure you label each clearly!

- Global constants
- Global variables
- Start of execution
- Function calls
- End of execution

NOTE: keep in mind that we in class are using a small subset of the Aarch64 vocabulary in this class. The compiler doesn't know that. It will probably use instructions that you are not familiar with. Look things up online as necessary.

Scan your work and submit it as a PDF via Moodle. Make sure you get a good scan! The text is small. We do not want to make things unnecessarily difficult for the TAs.

Add, commit, and push your code to csgit for good measure:

```
git add example1.c example1.s discussion.md
git commit -m "done with example code"
git push
git status # double check for uncommitted changes

```

### Exercise 2: Hello World

- Ensure you are logged into your Pi as the appropriate user, and working in the appropriate directory.
- Create a new Assembly program called `hello.s`. This program should print `Hello World!` and do nothing else
- Do your best to write the program without looking at the slides
- Compile and run the code manually to make sure it works
- Add, commit, and push your code to csgit

### Exercise 3: Hello World Test

- Create a test `test_hello.sh`
- Make the test executable so we can run the script: `chmod +x test_hello.sh`
- Optional: download the example test `add_two_test.sh` from Moodle. Feel free to use this code as a template
- Add logic to `test_hello.sh` to make sure your Assembly code compiles
- Add logic to `test_hello.sh`to make sure your Assembly code has the expected output
- Run your test. Put the output in `discussion.md`, clearly labeled
- When working on "real" code, it almost never works right on the first try. In fact, if the code seems to work on the first try, you should be suspicious. Did your code work on the first try? If not, what was wrong, and how did you fix it?
- Add, commit, and push your updates to csgit

### Exercise 4: Your First Assembly Program

Create a new Assembly program `age_this_year.s`. It should do the following:

- Prompt the user for the year they were born
- Read that value into a global variable
- Prompt the user for the current year
- Read that value into another global variable
- Compute what the user's age will be after their birthday this year
- Report the result

NOTE: this may take more lines of code than you expect! Please work incrementally. For example, you could do:

1. Start with your Hello World program. Update the name to `age_this_year.s`
2. Update the output to an appropriate prompt
3. Update it to accept a number from the user
4. Update it to print the number it just accepted (no math)
5. Etc

You will not be graded on the exact path you take. Experiment and find what works for you.

I would further encounrage you to **push to git any time you make progress**! Then if something goes wrong, you can easily go back to your last saved state:

```
git reset --hard # careful not to mindlessly copy-paste this
```

Make sure you have a test to exercise this code. Some people prefer to write the test early as a development tool. Others may prefer to write it at the end, right before turning in the work. Either is allowed.

Add, commit, and push your code to csgit
