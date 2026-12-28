title: Data Representation
date: 18 Feb, 2027
---

Please work through each exercise individually. Compare your answers with two peers. If there is any disagreement, talk it out until everyone is on the same page.

Please do the math by hand. Do not use a calculator or computer. This is important practice for the test. Show your work!

Make sure to include the appropriate prefixes on binary and hex values. The numbers 1011, 0b1011, and 0x1011 are very different! 

# Positive Integers

Recommended reading: sections 4.1, 4.2, and 4.4 from [Dive Into Systems](https://diveintosystems.org/book/index.html)

## Binary to Decimal

Convert each number from 8-bit binary to decimal. Show your work. 

1. Convert $0b10010001$ to decimal
1. Convert $0b01111001$ to decimal
1. Convert $0b00000000$ to decimal
1. Convert $0b11111111$ to decimal 
1. Convert $0b00110011$ to decimal 

## Decimal to Binary

Convert from decimal to 8-bit binary. Show your work. 

1. Convert $79$ to binary
1. Convert $36$ to binary
1. Convert $127$ to binary
1. Convert $7$ to binary
1. Convert $55$ to binary

## Binary Arithmetic

Perform each operation in binary. Convert to decimal to check your result. 

1. Compute $0b01110011 + 0b00001001$
1. Compute $0b00110011 + 0b10011001$
1. Compute $0b00011101 \times 0b00000011$
1. Compute $0b00000111 \times 0b00001001$

## Overflow

Which of the following operations will result in an overflow error using 8-bit binary?

1. Does $0b01101110 + 0b01000100$ overflow?
1. Does $0b01101110 + 0b11111111$ overflow?
1. Does $0b10001110 + 0b10000001$ overflow?
1. Does $0b00001100 \times 0b00001010$ overflow?

## Hexadecimal to/from Decimal

Convert values between decimal and hexadecimal. Show your work. 

1. Convert 250 to hex
1. Convert 172 to hex
1. Convert 0x9B to decimal 
1. Convert 0x75 to decimal 

## Hexadecimal to/from Binary

Convert values between binary and hexadecimal. Do not convert to decimal in between. Show your work.

1. Convert 0xE7 to binary
1. Convert 0x9B to binary
1. Convert 0b00011100 to hex
1. Convert 0b01011001 to hex

# Negative Integers

Recommended reading: section 4.3 and 4.5 from [Dive Into Systems](https://diveintosystems.org/book/index.html)

## Signed Magnitude

Convert decimal values to 8-bit signed magnitude binary. Show your work.

1. Convert $-123$ to signed magnitude binary
1. Convert $-98$ to signed magnitude binary
1. Convert $-56$ to signed magnitude binary

## Two's Complement

Convert decimal values to 8-bit two's complement binary. Show your work.

1. Convert $-123$ to two's complement binary. 
1. Convert $-98$ to two's complement binary. 
1. Convert $-56$ to two's complement binary.

## Binary Subtraction

Treat binary values below as 8-bit two's complement. Perform the subtractions in binary. Show your work. Convert to decimal to check your result.

1. Compute $0b00001001 - 0b01110011$
1. Compute $0b00000011 - 0b10011001$
1. Compute $0b00100011 - 0b00001001$

## Domain Comparison

1. What are the minimum and maximum values that can be represented as an 8-bit unsigned binary integer?
1. What are the minimum and maximum values that can be represented as an 8-bit signed binary integer?
1. What are the minimum and maximum values that can be represented as an 8-bit two's complement binary integer?

# Non-Integer Data

Recommended reading: section 4.8 from [Dive Into Systems](https://diveintosystems.org/book/index.html)

## Fixed Point

1. Convert $0b0101.1010$ to decimal.
1. Convert $0b110010.11$ to decimal. 

## Floating Point

In this exercise we'll walk through converting a 16-bit floating point value (also called IEEE half-precision) to decimal. You are *not* expected to memorize this process.

Start with the binary value: 0b1100100101100000

1. The first bit is the sign bit. What is it?
1. The next five bits are the exponent. What are they?
1. Convert the exponent bits to decimal. Treat them like an *unsigned* 5-bit binary integer
1. The remaining bits are called the mantissa. What are they?
1. Convert the mantissa bits to decimal. Treat them like an unsigned 10-bit binary integer
1. Now plug those values into the following formula (S=sign, E=exponent, M=mantissa). What's the result?
   $$$
   $(-1)^{S} \; \times \; 2^{E - 15} \; \times \; \left(1 + \frac{M}{1024}\right)$
   $$$
1. Why do we subtract 15 from the exponent? How does this affect the range of possible values?
1. Why do we divide the mantissa by 1024? How does this affect the range of possible values?
1. There is another half-precision floating point format (called `bfloat16`) which uses an 8-bit exponent and a 7-bit mantissa. How would this affect the range and precision?

## Serialized Data

Create a tiny 10 x 10 pixel image on your computer. Save it as a BMP or PNG. 

1. How many bytes of data do you need to express this image? Note: it probably uses 24-bit color. 
1. What is the size of the image (in bytes) on your computer? How do you explain the difference?
1. Now repeat the test using 100 x 100 pixels. How does your hypothesis hold up?

# Data Transformation

Classify each example as *compression*, *encryption*, or *hashing*. 

- Checking a downloaded file to see if it exactly matches a list of known malicious programs
- Checking if two 50GB backups are identical without transmitting all that data over the network
- Squishing a bunch of files into a ZIP archive
- VPN -- wrapping your data in a private "envelope" before sending it over the public internet on its way to your private network
- Ransomware -- Malicious software that scrambles a victim's files until unlocked by a key
- Checking if a password is (probably) correct without exposing its actual value

## Compression

1. Get a JPG image. Any image is fine as long as it's not blank. 
1. Open the image and save it as a PNG. What do you notice?
1. Open the PNG and save it as a JPG. Careful not to overwrite the original. Compare it to the original image. What do you notice?
1. Repeat the cycle again. What do you notice?

## Encryption

In this exercise you and a peer will perform RSA encryption by hand. You may use a calculator for the math.

Person A: create your public and private keys

1. Choose two prime numbers $p$ and $q$ between 50 and 100. Keep $p$ and $q$ secret
3. Compute the lowest common multiple of $p-1$ and $q-1$. This value is called $\lambda$. Keep $\lambda$ secret
4. Choose a prime number $e < \lambda$
5. Find a value $d$ such that $e \cdot d \equiv 1 \pmod{\lambda}$. Keep $d$ secret
2. Compute $n = pq$
6. Share $n$ and $e$ with person B. These two values make up your public key. Anyone can see this key and use it to send encrypted messages to you

Person B: encrypt a message for person A using their public key

1. Choose a number $m < n$. Keep $m$ secret
2. Compute $c = m^e \pmod{n}$
3. Share $c$ (your encrypted number) with person A

Person C: break the encryption

1. Determine the prime factors $p$ and $q$ of $n$ (which is part of the public key that anyone can see). Why is this possible for you but not a problem in general?
1. You also have $e$ from the public key
2. Repeat the steps above to compute $\lambda$ and then $d$
1. Compute $m = c^d \pmod{n}$

Person A: decrypt the message using your private key

1. Compute $m = c^d \pmod{n}$
1. Confirm with your partner that you have correctly decrypted their value





## Hashing


## Checksums
