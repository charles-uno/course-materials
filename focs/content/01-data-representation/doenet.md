# Data Representation

> **Do these exercises by hand. Do not use any calculator. This is important practice for the test.**

> **Binary results must be entered as 8-bit binary, with the prefix 0b. Hexadecimal results must be entered as 2-digit hex with the prefix 0x (unless otherwise indicated).**

## Positive Integers in Binary

### Exercise 1

Read Sections 4.1, 4.2, and 4.3 from the course textbook, [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below.

*(Open response)*

### Exercise 2

Convert 0b10010001 from binary to decimal by filling in the blanks, and performing the computation:

____ $\times 128+$ ____ $\times 64+$ ____ $\times 32+$ ____ $\times 16+$ ____ $\times 8+$ ____ $\times 4+$ ____ $\times 2+$ ____ $\times 1$

Total: ____

### Exercise 3

Convert 0b01111001 to decimal by filling in the blanks, and performing the computation:

____ $\times 128+$ ____ $\times 64+$ ____ $\times 32+$ ____ $\times 16+$ ____ $\times 8+$ ____ $\times 4+$ ____ $\times 2+$ ____ $\times 1$

Total: ____

### Exercise 4

Convert 0b00000000 to decimal. Answer: ____

### Exercise 5

Convert 0b11111111 to decimal. Answer: ____

### Exercise 6

Convert 0b00110011 to decimal. Answer: ____

### Exercise 7

Convert 79 from decimal to binary by filling in the blanks.

|  | Quotient | Remainder |
| --- | --- | --- |
| $79\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |

Result: ____ Make sure to enter it as an 8-bit binary number with the appropriate prefix including the appropriate prefix

### Exercise 8

Convert 36 from decimal to binary by filling in the blanks.

|  | Quotient | Remainder |
| --- | --- | --- |
| $36\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |

Result: ____. Make sure to enter it as an 8-bit binary number with the appropriate prefix

### Exercise 9

Convert 64 from decimal to 8-bit binary. Answer: ____

### Exercise 10

Convert 7 from decimal to 8-bit binary. Answer: ____

### Exercise 11

Convert 55 from decimal to 8-bit binary. Answer: ____

### Exercise 12

Compute binary addition 0b01110011 + 0b00001001. You may convert to decimal to check your answer, but please perform the operation in binary. Answer: ____

### Exercise 13

Compute binary addition 0b00110011 + 0b10011001. Answer: ____

### Exercise 14

Compute binary multiplication 0b00011101 * 0b00000011. Answer: ____

### Exercise 15

Compute binary multiplication 0b00000111 * 0b00001001. Answer: ____

## Hexadecimal

### Exercise 1

Convert 0xE7 to binary. Answer: ____

### Exercise 2

Convert 0x9B to binary. Answer: ____

### Exercise 3

Convert 0b00011100 to hexadecimal. Answer: ____

### Exercise 4

Convert 0b01011001 to hexadecimal. Answer: ____

### Exercise 5

Convert 0xE7 to decimal by filling in the blanks and performing the computation:

____ $\times 16+$ ____ $\times 1$

Result: ____

### Exercise 6

Convert 0x9B to decimal. Answer: ____

### Exercise 7

Convert 0x75 to decimal. Answer: ____

### Exercise 8

Convert 1677 to hexadecimal by filling in the blanks.

|  | Quotient | Remainder |
| --- | --- | --- |
| $1677\div 16$ | ____ | ____ |
| ____ $\div 16$ | ____ | ____ |
| ____ $\div 16$ | ____ | ____ |

Answer (a three digit hexadecimal number): ____

### Exercise 9

Convert 250 to hexadecimal. Answer: ____

### Exercise 10

Convert 172 to hexadecimal. Answer: ____

## Negatives in Binary

### Exercise 1

Read Sections 4.4, 4.5, and 4.8 from the course textbook, [Dive Into Systems](https://diveintosystems.org/book/index.html). Take notes as you read through these sections. After completing the reading, write a summary below. This summary will be graded manually. Note: this part may be done before, after, and/or during your work on the exercises below.

*(Open response)*

### Exercise 2

Convert -123 to signed magnitude binary by filling in the blanks.

Converting 123 to binary:

|  | Quotient | Remainder |
| --- | --- | --- |
| $123\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |
| ____ $\div 2$ | ____ | ____ |

The integer 123 in binary is: ____

By flipping the sign bit, we have that -123 in signed magnitude binary is: ____

### Exercise 3

Convert -98 to signed magnitude binary. Answer: ____

### Exercise 4

Convert -56 to signed magnitude binary. Answer: ____

### Exercise 5

Convert -123 to two's complement binary, by filling in the blanks.

From work in the previous section, 123 in binary is ____

Flipping the bits of the binary representation of 123, we get ____

Adding one to this, we get the two's complement binary representation of -123, which is ____

### Exercise 6

Convert -98 to two's complement binary. Answer: ____

### Exercise 7

Convert -56 to two's complement binary. Answer: ____

### Exercise 8

Compute binary subtraction 0b00001001 - 0b01110011. You may convert to decimal to check your answer, but please perform the operation in binary. Answer: ____

### Exercise 9

Compute binary subtraction 0b00000011 - 0b10011001. Answer: ____

### Exercise 10

When adding the two's complement binary numbers 0b01101110 and 0b01000100, does an overflow error occur?

- [x] Yes
- [ ] No

### Exercise 11

When adding the two's complement binary numbers 0b01101110 and 0b11111111, does an overflow error occur?

- [ ] Yes
- [x] No

### Exercise 12

When adding the two's complement binary numbers 0b10001110 and 0b11111111, does an overflow error occur?

- [ ] Yes
- [x] No

### Exercise 13

When adding the two's complement binary numbers 0b10001110 and 0b10000001, does an overflow error occur?

- [x] Yes
- [ ] No

### Exercise 14

What is the maximum integer that can be represented as an 8-bit unsigned binary integer? In binary: ____ In decimal: ____

### Exercise 15

What is the minimum integer that can be represented as an 8-bit unsigned binary integer? In binary: ____ In decimal: ____

### Exercise 16

What is the maximum integer that can be represented as an 8-bit two's complement binary integer? In binary: ____ In decimal: ____

### Exercise 17

What is the minimum integer that can be represented as an 8-bit two's complement binary integer? In binary: ____ In decimal: ____

## Fractions & Decimals

### Exercise 1

Convert 0b0101.1010 to decimal. Answer: ____

### Exercise 2

Convert 0b110010.11 to decimal. Answer: ____

### Exercise 3

This exercise walks you through converting the following IEEE 754 standard floating point binary number to decimal. You are **not** expected to memorize this process.

$$10111010100110000010000000000000$$

The first (left-most) bit is the sign bit. What is the sign bit? ____

Is the number above positive or negative?

- [ ] Positive
- [x] Negative

After the sign bit, then next eight bits are the exponent bits, representing an unsigned binary integer. What are these eight bits? ____ What is this integer in decimal? ____

The remaining bits are the significand bits. What are these bits? ____ Imagine there is a binary point before the start of these bits, and convert the resulting binary fixed point number into decimal. Your answer should be between 0 and 1. Answer: ____

To put these pieces together, we use:

$$(-1)^{\textrm{[sign bit]}}\times 2^{\textrm{[converted exponent bits]}} \times 1.\textrm{[converted significand bits]}$$

Filling in the blanks using your answers above, the computation is (this will not be correct until your answers above are correct):

$$(-1)^{$sign}\times 2^{$exponent-127} \times 1+$significand$$

Performing this computation, we get the decimal number: ____

## Structured Data

### Exercise 1

Look up an ASCII table. and use it to fill out the corresponding values for each character below. Enter values in decimal. **An ASCII table will be provided if you need one on the test.**

| **Character** | **ASCII Value** |
| --- | --- |
| H | ____ |
| h | ____ |
| a | ____ |
| Z | ____ |
| & | ____ |
| ? | ____ |
| ] | ____ |

### Exercise 2

Write the string `"CSCI241"` as a sequence of ASCII values. Leave unused cells empty. Don't forget the null byte at the end of the string.

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |

### Exercise 3

Write the string `"h3ll0 :)"` as a sequence of ASCII values. Leave unused cells empty.

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |

## Pencil and Paper

Work through the following exercies on paper, then upload them to Moodle as a PDF. Be sure to show your work for every exercise **in detail** in order to demonstrate that you understand the process.

### Exercise 1

Convert 0b01011001 from binary to decimal.

### Exercise 2

Convert 243 from decimal to binary.

### Exercise 3

Convert 0x13 from hexadecimal to binary (do not convert to decimal in between).

### Exercise 4

Convert 0b11110110 from binary to hexadecimal (do not convert to decimal in between).

### Exercise 5

Convert 0x13 from hex to decimal.

### Exercise 6

Convert 10957 from decimal to hex.

### Exercise 7

Convert -17 to 8-bit signed magnitude binary.

### Exercise 8

Convert -17 to 8-bit two's complement binary.

### Exercise 9

Compute the sum 0b11010111 + 0b01001001 of two's complement binary integers. Verify your computation by converting the summands and result to decimal.

### Exercise 10

Compute the difference 0b10000111 - 0b01001001 of two's complement binary integers. Convert all three integers to decimal to verify your answer.

### Exercise 11

Compute the product 0b00000110 * 0b00001111 of two's complement binary integers. Convert all three integers to decimal to verify your answer.

### Exercise 12

Convert the unsigned fixed point binary number 0b01.100010 into decimal.

### Exercise 13

Find each character in the table below, and fill in its ASCII value (in decimal).

| M | A | Z | a | z | 5 | 0 | ( | ~ | = | @ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ | ____ |

### Exercise 14

Write the string "Hardware Design" as a sequence of ASCII values, by matching up each character with its ASCII value. Don't forget the null character!
