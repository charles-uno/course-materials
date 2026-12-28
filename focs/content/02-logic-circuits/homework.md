title: Logic Circuits
date: 25 February, 2027
---

# Boolean Logic

Recommended reading: section 5.3 from [Dive Into Systems](https://diveintosystems.org/book/index.html)

## Pencil and Paper

Complete this work by by hand on paper. Submit a *legible* scan for grading.

1. Complete a truth table for each basic boolean function
1. Draw and label the logic gate for each basic boolean function
1. Complete the truth table below for the function `f(A,B,C) = (A and B) or (B and C)`, using the helper columns `A and B` and `B and C`.
1. Show that `A xor (A and B) = A and (not B)` by creating two truth tables, one for each side of the equation, and verifying that the (final) columns are identical.
1. Show that `A nand B = (not A) or (not B)` by creating two truth tables, one for each side of the equation, and verifying that the (final) columns are identical.
1. Create a truth table for the boolean function: `f(A, B, C) = (A xor B) or (B and C)`. Use two helper columns that make sense.
1. Use truth tables to show that the two boolean expressions are equal: `A and (B or C)` vs `(A and B) or (A and C)`
1. Use truth tables to determine whether the following is true for all A, B, C: `(A nand B) nand C = A nand (B nand C)`

## Circuitverse

Create a new project in [Circuitverse](https://circuitverse.org/simulator) for each of the following. Submit a screenshot

1. Create a circuit for the following expression: `f(A, B, C) = (A xor B ) or (B and C)`
1. Create a circuit for the following expression: `g(A, B) = (A == B)`. True if `A` and `B` are the same, false otherwise. Hint: there are several correct ways to do this comparison with basic gates
1. Create a circuit for `p(A, B) = A or (A or B)` and another circuit for `q(A, B) = (A or B)`. When you toggle the values of A and B, you should see that `p` and `q` are always equal. Use the Test Bench tool to cover all possible combinations. Submit a screenshot of the whole window, including the test results
1. Create a circuit `r(A, B) = p(A, B) == q(A, B)` from above. Update the Test Bench coverage to handle the single output (`r`) instead of the multiple outputs (`p` and `q`). Submit a screenshow of the test results

# Math Circuits

Recommended reading: section 5.4 and 5.4.1 from [Dive Into Systems](https://diveintosystems.org/book/index.html)

## Drawing Circuits

For each of the following circuits, do the following:
- Write out the truth table. List all output bits for each combination of input bits.
- Determine the boolean expression for each output bit. Use input bits and the boolean functions (AND, OR, NOT, XOR, NAND, NOR, XNOR)
- Draw the logic circuit

Circuits:

1. A one-bit adder. Input bit `A` is a one-bit integer. Input `B` is another one-bit integer. Output `S` is their sum. Output `C` is the carry-out in the event of an overflow.
1. A two-bit adder. Inputs bits are `A`, `B`, `C`, and `D`. Output bits `P`, `Q`, and `R`. Compute `0bAB + 0bCD = 0bPQR`
1. A one-bit multiplier. Inputs `A` and `B`, output `M`
1. A two-bit multiplier. Input bits are `A`, `B`, `C`, and `D`. Compute `0bAB * 0bCD = 0b??` -- How many output bits do you need?
1. A circuit to flip the sign of a four-bit two's complement integer: `0bABCD = -1 * 0bEFGH`. Hint: to flip the sign, flip all the bits then add 1; discard any overflow

## Circuitverse

These are the same circuits from above. Take your pencil-and-paper work from above and plug it into [Circuitverse](https://circuitverse.org/simulator). Use your truth table to create a Test Bench run for each circuit. Submit a screenshot that includes the test results

1. A one-bit adder
1. A two-bit adder
1. A one-bit multiplier
1. A two-bit multiplier
1. A circuit to flip the sign of a four-bit two's complement integer

# Control Circuits

Recommended reading: section 5.4.2 and 5.4.3 from [Dive Into Systems](https://diveintosystems.org/book/index.html)

## Pencil and Paper

For each of the following circuits, do the following:
- Write out the truth table. List all output bits for each combination of input bits.
- Determine the boolean expression for each output bit. Use input bits and the boolean functions (AND, OR, NOT, XOR, NAND, NOR, XNOR)
- Draw the logic circuit

Circuits:

1. A one-bit multiplexer. Input bits `A`, `B`, and `S`. Output bit `E`. When `S=1`, `E` matches `A`. Otherwise, `E` matches `B`
1. A two-bit multiplexer. Input bits are `A`, `B`, `C`, `D`, and `S`. Output bits are `E` and `F`. When `S=1`, `EF` matches `AB`. Otherwise, `EF` matches `CD`

## Circuitverse

**This is the big one. You can work together. Just make sure the work you turn in reflects your personal understanding**

Create a new circuit in Circuitverse. This circuit will be a one-bit calculator with memory. The circuit will have four input bits and a button. It will be quite complicated, so let's assemble it iteratively. Confirm correct behavior at every step and take lots of screenshots!

1. Create an latch with outputs `Q` and `-Q`. Confirm its behavior.
2. Add an input bit `A`. Connect it to the latch. When `A=1`, set `Q=1`. When `A=0`, set `Q=0`.
3. Add an input button (gray circle right next to the input bit). Update your circuit so that the latch only changes when you press the button. That is: `A` does not change anything on its own. Whenever you press the button, set `Q=A`. (the button is basically the CPU clock -- more on this later in the semester!)
4. Add a second input B. Compute `P=A*B` (one-bit multiplication). Instead of writing `Q=A`, write `Q=P`. Make sure your button still works.
5. Compute `S=A+B` (one-bit addition, no carry). Then add another input bit, `C`, to choose which operation to perform. If `C=0`, perform multiplication (set `Q=P` when you hit the button). If `C=1`, perform addition (set `Q=S` when you hit the button)
6. Add another latch. Add a final input bit, `D`, to specify the destination. If `D=0`, write to `Q` when you hit the button (no change to the new latch). If `D=1`, write to the new latch instead (no change to `Q`).
7. This is a lot of moving parts! Move things around to make sure the grader can easily see what's going on. This part is important. If the grader is annoyed, scores go down.
