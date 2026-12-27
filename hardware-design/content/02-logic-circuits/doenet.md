# Logic Circuits

## Boolean Functions

Complete the truth table for each of the basic boolean functions below.

| $A$ | $B$ | $A \textrm{ OR } B$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

| $A$ | $B$ | $A \textrm{ AND } B$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

| $A$ | $\textrm{ NOT } A$ |
| --- | --- |
| 0 | ____ |
| 1 | ____ |

| $A$ | $B$ | $A \textrm{ NAND } B$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

| $A$ | $B$ | $A \textrm{ NOR } B$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

| $A$ | $B$ | $A \textrm{ XOR } B$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

## Logic Gates

Read Section 5.3 from the course textbook, [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below.

*(Open response)*

For each logic gate pictured below, select the basic Boolean function that it corresponds to.

*[Diagram: Logic gate/circuit with labels: A, B, ? — see `doenet.html`]*

- [ ] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [ ] NOT A
- [x] A OR B
- [ ] A XOR B

*[Diagram: Logic gate/circuit with labels: A, B, ? — see `doenet.html`]*

- [x] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [ ] NOT A
- [ ] A OR B
- [ ] A XOR B

*[Diagram: Logic gate/circuit with labels: A, B, ? — see `doenet.html`]*

- [ ] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [ ] NOT A
- [ ] A OR B
- [x] A XOR B

*[Diagram: Logic gate/circuit with labels: A, B, ? — see `doenet.html`]*

- [ ] A AND B
- [x] A NAND B
- [ ] A NOR B
- [ ] NOT A
- [ ] A OR B
- [ ] A XOR B

*[Diagram: Logic gate/circuit with labels: A, B, ? — see `doenet.html`]*

- [ ] A AND B
- [ ] A NAND B
- [x] A NOR B
- [ ] NOT A
- [ ] A OR B
- [ ] A XOR B

*[Diagram: Logic gate/circuit with labels: A, ? — see `doenet.html`]*

- [ ] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [x] NOT A
- [ ] A OR B
- [ ] A XOR B

## Boolean Expressions

Complete the truth table below for the function

$$f(A,B,C) = (A \textrm{ AND } B)\textrm{ OR }(B \textrm{ AND }C),$$

using the helper columns $A \textrm{ AND } B$ and $B \textrm{ AND }C$.

| $A$ | $B$ | $C$ | $A \textrm{ AND } B$ | $B \textrm{ AND }C$ | $(A \textrm{ AND } B)\textrm{ OR }$ $(B \textrm{ AND }C)$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | ____ | ____ | ____ |
| 0 | 0 | 1 | ____ | ____ | ____ |
| 0 | 1 | 0 | ____ | ____ | ____ |
| 0 | 1 | 1 | ____ | ____ | ____ |
| 1 | 0 | 0 | ____ | ____ | ____ |
| 1 | 0 | 1 | ____ | ____ | ____ |
| 1 | 1 | 0 | ____ | ____ | ____ |
| 1 | 1 | 1 | ____ | ____ | ____ |

Show that

$$A\textrm{ XOR }(A \textrm{ AND } B) = A \textrm{ AND } (\textrm{NOT } B)$$

by creating two truth tables, one for each side of the equation, and verifying that the (final) columns are identical.

| $A$ | $B$ | $A \textrm{ AND } B$ | $A \textrm{ XOR } (A\textrm{ AND }B)$ |
| --- | --- | --- | --- |
| 0 | 0 | ____ | ____ |
| 0 | 1 | ____ | ____ |
| 1 | 0 | ____ | ____ |
| 1 | 1 | ____ | ____ |

| $A$ | $B$ | $\textrm{NOT } B$ | $A \textrm{ AND } (\textrm{NOT }B)$ |
| --- | --- | --- | --- |
| 0 | 0 | ____ | ____ |
| 0 | 1 | ____ | ____ |
| 1 | 0 | ____ | ____ |
| 1 | 1 | ____ | ____ |

Show that

$$A\textrm{ NAND } B = (\textrm{NOT } A) \textrm{ OR } (\textrm{NOT } B)$$

by creating two truth tables, one for each side of the equation, and verifying that the (final) columns are identical.

| $A$ | $B$ | $A \textrm{ NAND } B$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

| $A$ | $B$ | $\textrm{NOT } A$ | $\textrm{NOT } B$ | $(\textrm{NOT } A) \textrm{ OR } (\textrm{NOT }B)$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | ____ | ____ | ____ |
| 0 | 1 | ____ | ____ | ____ |
| 1 | 0 | ____ | ____ | ____ |
| 1 | 1 | ____ | ____ | ____ |

## Logic Circuits

### Exercise 1

Read Section 5.4.1 from the course textbook, [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below.

*(Open response)*

### Exercise 2

*[Diagram: Logic gate/circuit with labels: A, B, C, f(A,B,C) — see `doenet.html`]*

For the logic circuit pictured above, complete the following truth table.

| $A$ | $B$ | $C$ | $f(A,B,C)$ |
| --- | --- | --- | --- |
| 0 | 0 | 0 | ____ |
| 0 | 0 | 1 | ____ |
| 0 | 1 | 0 | ____ |
| 0 | 1 | 1 | ____ |
| 1 | 0 | 0 | ____ |
| 1 | 0 | 1 | ____ |
| 1 | 1 | 0 | ____ |
| 1 | 1 | 1 | ____ |

Complete the definition of $f$ for the logic circuit above:

$f(A,B,C) = (A$ `[AND / NAND / NOR / NOT / OR / XOR]` $B)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ `[AND / NAND / NOR / NOT / OR / XOR]` $C)$

### Exercise 3

*[Diagram: Logic gate/circuit with labels: A, B, C, g(A,B,C) — see `doenet.html`]*

For the logic circuit pictured above, complete the following truth table.

| $A$ | $B$ | $C$ | $g(A,B,C)$ |
| --- | --- | --- | --- |
| 0 | 0 | 0 | ____ |
| 0 | 0 | 1 | ____ |
| 0 | 1 | 0 | ____ |
| 0 | 1 | 1 | ____ |
| 1 | 0 | 0 | ____ |
| 1 | 0 | 1 | ____ |
| 1 | 1 | 0 | ____ |
| 1 | 1 | 1 | ____ |

Complete the definition of $g$ for the logic circuit above:

$g(A,B,C) = (A$ `[AND / NAND / NOR / NOT / OR / XOR]` $B)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ `[AND / NAND / NOR / NOT / OR / XOR]` $($ `[AND / NAND / NOR / NOT / OR / XOR]` $C))$

### Exercise 4

Consider the boolean function $e(A,B)$ with logic circuit pictured below.

*[Diagram: Logic gate/circuit with labels: A, B, e(A,B) — see `doenet.html`]*

For the logic circuit pictured above, complete the following truth table.

| $A$ | $B$ | $e(A,B)$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

Complete the definition of $e$ for the logic circuit above:

$e(A,B) =$ `[AND / NAND / NOR / NOT / OR / XOR]` $(A$ `[AND / NAND / NOR / NOT / OR / XOR]` $B)$

Looking at the truth table for this function, how would you describe it more simply?

*(Open response)*

## Control Circuits

When programming, we often want to write a program that does one thing under certain conditions, and a different thing under different conditions. For example, in Python:

```
if x == 1: 
    print("that number is 1”)
else:
    print("that number is not 1”)

```

In this lab, you'll figure out how this works at the level of logic circuits.

### Exercise 1

We'll start with the simplest case: suppose we have two 1-bit binary integers $A$ and $B$. Suppose we have another 1-bit number, $S$. When $S$ is 1, we want to use the value $A$. When $S$ is 0, we want to use the value $B$. Call the value used `result`.

Note: Think of $S$ as the true/false value of a condition in an `if` statement, such as `x == 1` above.

Complete the table the values of "result” for all combinations of values for A, B, and S.

| $A$ | $B$ | $S$ | `result` |
| --- | --- | --- | --- |
| 0 | 0 | 0 | ____ |
| 0 | 0 | 1 | ____ |
| 0 | 1 | 0 | ____ |
| 0 | 1 | 1 | ____ |
| 1 | 0 | 0 | ____ |
| 1 | 0 | 1 | ____ |
| 1 | 1 | 0 | ____ |
| 1 | 1 | 1 | ____ |

Now find a formula for `result` in terms of $A$, $B$, and $S$, using basic boolean functions (AND, OR, NOT, NAND, NOR, XOR). Hint: remember, if $S$ is 1, use the value of $A$; if $S$ is 0, use the value of $B$.

`result` $(A,B,S)=(S$ `[AND / NAND / NOR / NOT / OR / XOR]` $A)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(($NOT $S)$ `[AND / NAND / NOR / NOT / OR / XOR]` $B)$

### Exercise 2

Next, suppose we have two 2-bit binary integers, $AB$ and $CD$ (where $A$, $B$, $C$, and $D$ are the individual bits. Suppose we also have a 1-bit number, $S$. When $S$ is 1, we want to use the integer $AB$. When $S$ is 0, we want to use the integer $CD$. Call the value used $EF$ (where $E$ and $F$ are individual bits).

Complete the table the values of $E$ and $F$ for all combinations of values for $AB$, $CD$, and $S$.

| $A$ | $B$ | $C$ | $D$ | $S$ | $E$ |  |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | ____ | ____ |
| 0 | 0 | 0 | 0 | 1 | ____ | ____ |
| 0 | 0 | 0 | 1 | 0 | ____ | ____ |
| 0 | 0 | 0 | 1 | 1 | ____ | ____ |
| 0 | 0 | 1 | 0 | 0 | ____ | ____ |
| 0 | 0 | 1 | 0 | 1 | ____ | ____ |
| 0 | 0 | 1 | 1 | 0 | ____ | ____ |
| 0 | 0 | 1 | 1 | 1 | ____ | ____ |
| 0 | 1 | 0 | 0 | 0 | ____ | ____ |
| 0 | 1 | 0 | 0 | 1 | ____ | ____ |
| 0 | 1 | 0 | 1 | 0 | ____ | ____ |
| 0 | 1 | 0 | 1 | 1 | ____ | ____ |
| 0 | 1 | 1 | 0 | 0 | ____ | ____ |
| 0 | 1 | 1 | 0 | 1 | ____ | ____ |
| 0 | 1 | 1 | 1 | 0 | ____ | ____ |
| 0 | 1 | 1 | 1 | 1 | ____ | ____ |
| 1 | 0 | 0 | 0 | 0 | ____ | ____ |
| 1 | 0 | 0 | 0 | 1 | ____ | ____ |
| 1 | 0 | 0 | 1 | 0 | ____ | ____ |
| 1 | 0 | 0 | 1 | 1 | ____ | ____ |
| 1 | 0 | 1 | 0 | 0 | ____ | ____ |
| 1 | 0 | 1 | 0 | 1 | ____ | ____ |
| 1 | 0 | 1 | 1 | 0 | ____ | ____ |
| 1 | 0 | 1 | 1 | 1 | ____ | ____ |
| 1 | 1 | 0 | 0 | 0 | ____ | ____ |
| 1 | 1 | 0 | 0 | 1 | ____ | ____ |
| 1 | 1 | 0 | 1 | 0 | ____ | ____ |
| 1 | 1 | 0 | 1 | 1 | ____ | ____ |
| 1 | 1 | 1 | 0 | 0 | ____ | ____ |
| 1 | 1 | 1 | 0 | 1 | ____ | ____ |
| 1 | 1 | 1 | 1 | 0 | ____ | ____ |
| 1 | 1 | 1 | 1 | 1 | ____ | ____ |

Which input bits are used to compute $E$? Select all.

- [x] $A$
- [ ] $B$
- [x] $C$
- [ ] $D$
- [x] $S$

Now find a formula for $E$.

Your formula will be in terms of $A$, $C$, and $S$, using basic boolean functions (AND, OR, NOT, NAND, NOR, XOR). Hint: remember your formula for the two-way 1-bit multiplexer.

$E(A,C,S)=(S$ `[AND / NAND / NOR / NOT / OR / XOR]` $A)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(($ `[AND / NAND / NOR / NOT / OR / XOR]` $S)$ `[AND / NAND / NOR / NOT / OR / XOR]` $C)$

Which input bits are used to compute $F$? Select all.

- [ ] $A$
- [x] $B$
- [ ] $C$
- [x] $D$
- [x] $S$

Now find a formula for $F$.

Your formula will be in terms of $B$, $D$, and $S$, using basic boolean functions (AND, OR, NOT, NAND, NOR, XOR).

$F(B,D,S)=(S$ `[AND / NAND / NOR / NOT / OR / XOR]` $B)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(($ `[AND / NAND / NOR / NOT / OR / XOR]` $S)$ `[AND / NAND / NOR / NOT / OR / XOR]` $D)$

## Arithmetic with Circuits

### Exercise 1

The possible results of adding two 1-bit integers (in binary) are:

$$0 + 0 = 0$$

$$1 + 0 = 1$$

$$0 + 1 = 1$$

$$1 + 1 = 10$$

In the last case, we require two digits (to avoid an overflow error). So, addition of two single digit binary numbers will have two outputs: one output for the resulting one's digit (call this output $sum(A,B)$), and one output for the resulting carry digit (call this output $carry(A,B)$). Fill in the truth table below for these operations.

| $A$ | $B$ | $sum(A,B)$ | $carry(A,B)$ |
| --- | --- | --- | --- |
| 0 | 0 | ____ | ____ |
| 0 | 1 | ____ | ____ |
| 1 | 0 | ____ | ____ |
| 1 | 1 | ____ | ____ |

Each of these is the same as a boolean operation you've seen before (AND, OR, NOT, NAND, NOR, or XOR).

Which operation matches $sum(A,B)$? 

- [ ] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [ ] NOT A
- [ ] A OR B
- [x] A XOR B

Which operation matches $carry(A,B)$? 

- [x] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [ ] NOT A
- [ ] A OR B
- [ ] A XOR B

### Exercise 2

Next, we'll build a logic circuit that can perform 2-bit addition. Let's remember our algorithm for addition. To add `0b11` and `0b01`,

*[Image: Example showing how to add binary numbers 11 and 01 to get 100 (`two_bit_sum.jpg`)]*

Starting from the right, we add 1 and 1 to get 0 with a 1 to carry. Then, we add the carried digit to 1 and 0 to get 0 with another 1 to carry. This last carry gives us the leading 1.

We need three bits to represent the sum (with no overflow error). From left to right, we'll call them four_digit (this is the 1 above), two_digit, and one_digit, describing the meaning of the digit in binary. We'll refer to the carry digits as carry_one (rightmost) and carry_two (leftmost, would be overflow if we were limited to two bits).

Label the bits of the numbers we are adding as AB and CD. In the example above, A would be 1 (blue), B would be 1 (red), C would be 0, and D would be 1 (green). Complete the truth table below with the results for one_digit, carry_one, two_digit, carry_two, and four_digit. You may find it helpful to write out the computations by hand before filling in the table.

| $A$ | $B$ | $C$ | $D$ | one_digit | carry_one | two_digit | carry_two | four_digit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | ____ | ____ | ____ | ____ | ____ |
| 0 | 0 | 0 | 1 | ____ | ____ | ____ | ____ | ____ |
| 0 | 0 | 1 | 0 | ____ | ____ | ____ | ____ | ____ |
| 0 | 0 | 1 | 1 | ____ | ____ | ____ | ____ | ____ |
| 0 | 1 | 0 | 0 | ____ | ____ | ____ | ____ | ____ |
| 0 | 1 | 0 | 1 | ____ | ____ | ____ | ____ | ____ |
| 0 | 1 | 1 | 0 | ____ | ____ | ____ | ____ | ____ |
| 0 | 1 | 1 | 1 | ____ | ____ | ____ | ____ | ____ |
| 1 | 0 | 0 | 0 | ____ | ____ | ____ | ____ | ____ |
| 1 | 0 | 0 | 1 | ____ | ____ | ____ | ____ | ____ |
| 1 | 0 | 1 | 0 | ____ | ____ | ____ | ____ | ____ |
| 1 | 0 | 1 | 1 | ____ | ____ | ____ | ____ | ____ |
| 1 | 1 | 0 | 0 | ____ | ____ | ____ | ____ | ____ |
| 1 | 1 | 0 | 1 | ____ | ____ | ____ | ____ | ____ |
| 1 | 1 | 1 | 0 | ____ | ____ | ____ | ____ | ____ |
| 1 | 1 | 1 | 1 | ____ | ____ | ____ | ____ | ____ |

The output one_digit can be computed from the input bits B and D. Which basic boolean function is used for this computation?

one_digit$(B,D)=B$ `[AND / NAND / NOR / NOT / OR / XOR]` $D$

The output carry_one can be computed from the input bits B and D. Which basic boolean function is used for this computation?

carry_one$(B,D)=B$ `[AND / NAND / NOR / NOT / OR / XOR]` $D$

The output two_digit can be computed from the input bits A, B, C, and D. Which basic boolean functions are used for this computation?

two_digit$(A,B,C,D)=(A$ `[AND / NAND / NOR / NOT / OR / XOR]` $C)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ `[AND / NAND / NOR / NOT / OR / XOR]` $D)$

The output carry_two can be computed from the input bits A, B, C, and D. Which basic boolean functions are used for this computation?

carry_two$(A,B,C,D)=(A$ `[AND / NAND / NOR / NOT / OR / XOR]` $C)$ OR $((A$ OR $C)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ `[AND / NAND / NOR / NOT / OR / XOR]` $D)$

The output four_digit can be computed from the input bits A, B, C, and D. Which basic boolean functions are used for this computation?

four_digit$(A,B,C,D)=(A$ `[AND / NAND / NOR / NOT / OR / XOR]` $C)$ OR $((A$ OR $C)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ `[AND / NAND / NOR / NOT / OR / XOR]` $D)$

Note: you will later build a logic circuit in Circuitverse to perform the 2-bit addition computation, and use the truth table produced above to test your circuit.

### Exercise 3

When we multiply two 1-bit binary numbers, the result will always be 1-bit, which we'll call $mul(A,B)$. Complete the table below for all combinations of $A$ and $B$.

| $A$ | $B$ | $mul(A,B)$ |
| --- | --- | --- |
| 0 | 0 | ____ |
| 0 | 1 | ____ |
| 1 | 0 | ____ |
| 1 | 1 | ____ |

This is the same as a boolean operation you've seen before (AND, OR, NOT, NAND, NOR, or XOR).

Which operation matches $mul(A,B)$? 

- [x] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [ ] NOT A
- [ ] A OR B
- [ ] A XOR B

### Exercise 4

Next, let's remember how 2-bit multiplication works. We'll multiply `0b11` and `0b11`.

*[Image: Example showing how to multiply binary numbers 11 and 11 (`Screenshot 2024-09-17 at 8.53.46 PM.png`)]*

We will need four bits to express the result of multiplying two 2-bit integers. We'll call these bits (from left to right) eight_digit, four_digit, two_digit, one_digit.

Label the bits of the numbers we are multiplying as $AB$ and $CD$. In the example above, $A$ would be 1 (blue), $B$ would be 1 (red), $C$ would be 1 (orange), and $D$ would be 1 (green).

The output one_digit can be computed from the input bits B and D. Which basic boolean function is used for this computation?

one_digit$(B,D)=B$ `[AND / NAND / NOR / NOT / OR / XOR]` $D$

The output two_digit can be computed from the input bits A, B, C, and D. Which basic boolean functions are used for this computation?

two_digit$(A,B,C,D)=(A$ `[AND / NAND / NOR / NOT / OR / XOR]` $D)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ `[AND / NAND / NOR / NOT / OR / XOR]` $C)$

The output four_digit can be computed from the input bits A, B, C, and D. Which basic boolean functions are used for this computation?

four_digit$(A,B,C,D)=((A$ AND $D)$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ AND $C))$ `[AND / NAND / NOR / NOT / OR / XOR]` $(A$ `[AND / NAND / NOR / NOT / OR / XOR]` $C)$

The output eight_digit can be computed from the input bits A, B, C, and D. Which basic boolean functions are used for this computation?

eight_digit$(A,B,C,D)=A$ `[AND / NAND / NOR / NOT / OR / XOR]` $B$ `[AND / NAND / NOR / NOT / OR / XOR]` $C$ `[AND / NAND / NOR / NOT / OR / XOR]` $D$

### Exercise 5

Read Section 5.4.2 from the course textbook, [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below.

*(Open response)*

### Exercise 6

Finally, let's build a circuit to perform negation for two's complement binary integers. Recall that we can negate a two's complement binary integer by flipping the bits, and adding 1. This is what our circuit will do.

First, let's figure out how we can flip a single bit $A$, calling the result $flip(A)$. Complete the table below for all values of $A$.

| $A$ | $flip(A)$ |
| --- | --- |
| 0 | ____ |
| 1 | ____ |

This is the same as a boolean operation you've seen before (AND, OR, NOT, NAND, NOR, or XOR).

Which operation matches $flip(A)$? 

- [ ] A AND B
- [ ] A NAND B
- [ ] A NOR B
- [x] NOT A
- [ ] A OR B
- [ ] A XOR B

Next, let's remember how we can add 1 to a 4-bit binary integer. We'll add 1 to `0b1011`.

*[Image: Example showing how to add 1 to binary number 1011 (`Screenshot 2024-09-17 at 9.35.59 PM.png`)]*

We will need four bits to express the result of adding 1 to a 4-bit integer (remember that we'll ignore any final carry digit). We'll call these bits (from left to right) eight_digit, four_digit, two_digit, one_digit.

Label the bits of the number we are adding 1 to as $ABCD$. In the example above, $A$ would be 1 (blue), $B$ would be 0 (red), $C$ would be 1 (orange), and $D$ would be 1 (green).

The output one_digit can be computed from the input bit $D$. Which basic boolean function is used for this computation?

one_digit$(D)=$ `[AND / NAND / NOR / NOT / OR / XOR]` $D$

The output two_digit can be computed from the input bits $C$ and $D$. Which basic boolean function is used for this computation?

two_digit$(C,D)=C$ `[AND / NAND / NOR / NOT / OR / XOR]` $D$

The output four_digit can be computed from the input bits $B$, $C$, and $D$. Which basic boolean functions are used for this computation?

four_digit$(B,C,D)=B$ `[AND / NAND / NOR / NOT / OR / XOR]` $(C$ `[AND / NAND / NOR / NOT / OR / XOR]` $D)$

The output eight_digit can be computed from the input bits $A$, $B$, $C$, and $D$. Which basic boolean functions are used for this computation?

eight_digit$(A,B,C,D)=A$ `[AND / NAND / NOR / NOT / OR / XOR]` $(B$ `[AND / NAND / NOR / NOT / OR / XOR]` $C$ `[AND / NAND / NOR / NOT / OR / XOR]` $D)$

Note: you will later build a logic circuit in Circuitverse to negate 4-bit two's complement integers.

## Moodle Work

The following exercises use the online circuit simulator [Circuitverse](https://circuitverse.org/simulator)

> **Turn this part in as a PDF on Moodle. Include scans and screenshots as noted below.**

### Exercise 1

Work through this on paper. Include a photo in the PDF you submit to Moodle.

Create a truth table for the boolean function. Use two helper columns that make sense.

$$f(A, B, C) = (A \textrm{ xor } B) \textrm{ or } (B \textrm{ and } C)$$

### Exercise 2

Work through this on paper. Include a photo in the PDF you submit to Moodle.

Use truth tables to show that the two boolean expressions below are equal:

$$A \textrm{ and } (B \textrm{ or } C) = (A \textrm{ and } B) \textrm{ or } (A \textrm{ and } C)$$

using truth tables.

### Exercise 3

Work through this on paper. Include a photo in the PDF you submit to Moodle.

Use truth tables to determine whether the following is true for all A, B, C:

$$(A \textrm{ nand } B) \textrm{ nand } C = A \textrm{ nand } (B \textrm{ nand } C)$$

### Exercise 4

Create a new project in Circuitverse. Build a logic circuit for the following expression. It's the same one from above. Take a screenshot of your circuit and include it in the PDF you submit via Moodle.

$$f(A, B, C) = (A \mathrm{ xor } B ) \mathrm{ or } (B \mathrm{ and } C)$$

Hints:

- There will be three inputs and one output.
- You will need to use two AND gates, and one OR gate.

Using your truth table from above, create tests for your circuit. Cover all possible combinations of A, B, and C. Run your tests and view the detailed test results. Submit a screenshot.

### Exercise 5

Create a new project on Circuitverse. Create a logic circuit which checks if two values are equal. It should match the following truth table:

| $A$ | $B$ | $A == B$ |
| --- | --- | --- |
| $1$ | $1$ | $1$ |
| $1$ | $0$ | $0$ |
| $0$ | $1$ | $0$ |
| $0$ | $0$ | $1$ |

Hint: there are several different ways to do this! How few gates can you use?

Using the truth table provided above, create tests for all possible combinations of A and B. Run your tests. Submit a screenshot of the entire window, including the detailed test results.

### Exercise 6

Create a new project in Circuitverse. Create logic circuits for these two expressions:

$$f(A, B) = A \textrm{ or } (A \textrm{ or } B)$$

$$g(A, B) = (A \textrm{ or } B)$$

You will be testing the equality of these two expressions. When you toggle the values of A and B, you should see that f(A, B) and g(A, B) always have the same value.

Create tests for all possible combinations of A and B, and the corresponding results for f(A, B) and g(A, B). Run your tests and submit a screenshot of your circuit along with the detailed test results.

Next, modify your circuit to use the equality test you developed above (Exercise 5). Instead of two outputs, you should now have a single output:

$$h(A, B) = f(A, B) == G(A, B)$$

Update your tests to cover h(A, B) instead of f(A, B) and g(A, B). Run the tests. Submit a screenshot of your circuit along with the detailed test results.

### Exercise 7

Create a new project in Circuitverse. Build a circuit that negates a four-bit two's compliment number. There should be four input bits and four output bits.

- Start by creating a truth table to figure out the logical expression for each bit.
- You may find it easier to start with two input bits and two output bits as you figure things out.

### Exercise 8

**This is the big one.**

Create a new circuit in Circuitverse. This circuit will be a one-bit calculator with memory. The circuit will have four input bits and a button. It will be quite complicated, so let's assemble it iteratively. Confirm correct behavior at every step and take lots of screenshots!

1. Create an latch with outputs Q and -Q. Confirm its behavior.
2. Add an input bit A. Connect it to the latch. When A=1, set Q=1. When A=0, set Q=0.
3. Add an input button (gray circle right next to the input bit). Update your circuit so that the latch only changes when you press the button. That is: A does not change anything on its own. Whenever you press the button, set Q=A.
4. Add a second input B. Compute P=A*B (one-bit multiplication). Instead of writing Q=A, write Q=P. Make sure your button still works.
5. Compute S=A+B (one-bit addition, no carry). Then add another input bit, C, to choose which operation to perform. If C=0, perform multiplication (set Q=P when you hit the button). If C=1, perform addition (set Q=S when you hit the button)
6. Add another latch. Add a final input bit, D, to specify the destination. If D=0, write to Q when you hit the button (no change to the new latch). If D=1, write to the new latch instead (no change to Q).
7. This is a lot of moving parts! Move things around to make sure the grader can easily see what's going on. This part is important. If the grader is annoyed, scores go down.
