---
tags: [index, numbers]
status: index
gen: b175e02ee128
---
# Number Systems and Data - Index

How computers store numbers and text. Everything else in firmware builds on this: registers are bit patterns, and hex is how you read them.

## Bases
- [[Number Base]]: The number of distinct digits a positional number system uses: 2 for binary, 10 for decimal, 16 for hex
- [[Binary]]: Base 2: every digit (bit) is 0 or 1
- [[Decimal]]: Base 10, the everyday number system
- [[Hexadecimal]]: Base 16 (0-9, A-F)
- [[Octal]]: Base 8; one digit is 3 bits
- [[Positional Notation]]: Each digit's value is the digit times the base raised to its position
- [[Base Conversion]]: Turning a number from one base into another, e.g
- [[Bit Weight]]: The value a bit contributes when set: bit n is worth 2^n
- [[Powers of Two]]: 1, 2, 4, 8 

## Units of data
- [[Bit]]: The smallest unit of data: a single 0 or 1
- [[Nibble]]: Four bits, one hex digit
- [[Byte]]: Eight bits, the smallest addressable unit of memory on almost every CPU
- [[Octet]]: Exactly 8 bits
- [[Word]]: The CPU's natural data size: 32 bits on ARM Cortex-M
- [[Halfword]]: 16 bits on ARM
- [[Doubleword]]: 64 bits on ARM
- [[Kibibyte]]: 1024 bytes
- [[Mebibyte]]: 1024 KiB = 1,048,576 bytes
- [[Most Significant Bit]]: The bit with the highest weight
- [[Least Significant Bit]]: The bit with the lowest weight (bit 0)
- [[Most Significant Byte]]: The byte holding the highest-weight bits of a multi-byte value

## Integers
- [[Unsigned Integer]]: An integer with no sign: n bits hold 0 to 2^n - 1
- [[Signed Integer]]: An integer that can be negative
- [[Two's Complement]]: The standard way to store signed integers: negate by inverting all bits and adding 1
- [[Ones' Complement]]: Negating by inverting every bit
- [[Sign and Magnitude]]: Storing a sign bit plus a magnitude
- [[Sign Bit]]: The MSB of a signed number: 1 means negative
- [[Sign Extension]]: Widening a signed value by copying its sign bit into the new upper bits, so -1 stays -1
- [[Zero Extension]]: Widening an unsigned value by filling the new upper bits with 0
- [[Integer Overflow]]: A result too big for its type
- [[Wraparound]]: Unsigned arithmetic going past the maximum back to 0 (or below 0 to the maximum)
- [[Modular Arithmetic]]: Arithmetic that wraps at a fixed modulus
- [[Saturation Arithmetic]]: Clamping a result to the type's min/max instead of wrapping
- [[Carry]]: The bit that overflows out of an addition
- [[Borrow]]: The bit needed by a subtraction when the minuend is smaller
- [[Integer Range]]: The min and max a type can hold, e.g

## Bit manipulation
- [[Bit Mask]]: A pattern with 1s in the bit positions you care about, used with AND/OR/XOR to read or change only those bits
- [[Set a Bit]]: reg OR= (1U shifted left by n)
- [[Clear a Bit]]: reg AND= NOT(1U shifted left by n)
- [[Toggle a Bit]]: reg XOR= (1U shifted left by n)
- [[Test a Bit]]: (reg AND (1U shifted left by n)) is non-zero if bit n is set
- [[Bit Field (register)]]: A group of adjacent bits in a register that together hold one setting, e.g
- [[Register Field Access]]: Read: (reg AND mask) shifted right by pos
- [[Shift Left]]: Moves bits toward the MSB; each place multiplies by 2
- [[Logical Shift Right]]: Moves bits toward the LSB filling with 0: divides an unsigned value by 2 per place
- [[Arithmetic Shift Right]]: Moves bits right copying the sign bit: divides a signed value by 2 per place (rounding toward minus infinity)
- [[Rotate]]: A shift where bits falling off one end come back in at the other
- [[Population Count]]: The number of 1 bits in a value
- [[Leading Zero Count]]: The number of 0 bits above the highest set bit
- [[Parity]]: Whether a value has an odd or even number of 1 bits
- [[Power-of-Two Check]]: x is a power of two if x is non-zero and (x AND (x - 1)) is 0
- [[Bit Reversal]]: Reversing the order of bits
- [[Byte Swap]]: Reversing the order of bytes in a word, to convert between endiannesses
- [[Alternating Bit Pattern]]: 0xAA and 0x55: alternating 1s and 0s, used to test memory and buses for stuck or shorted lines

## Representation
- [[Endianness]]: The order bytes of a multi-byte value are stored in memory
- [[Little-Endian]]: Least significant byte at the lowest address
- [[Big-Endian]]: Most significant byte at the lowest address
- [[Fixed-Point Arithmetic]]: Storing fractions as scaled integers (e.g
- [[Q Format]]: A fixed-point notation: Qm.n has m integer bits and n fractional bits
- [[Floating Point]]: Numbers stored as sign, exponent and mantissa, giving a huge range with limited precision
- [[IEEE 754]]: The standard floating-point format
- [[Single Precision]]: 32-bit IEEE 754: 1 sign, 8 exponent, 23 fraction bits
- [[Double Precision]]: 64-bit IEEE 754: 1 sign, 11 exponent, 52 fraction bits
- [[Mantissa]]: The digits part of a floating-point number
- [[Exponent (floating point)]]: The power-of-two scale of a floating-point number
- [[NaN]]: A special float meaning "not a number", e.g
- [[Infinity (floating point)]]: A special float for results too large to represent, e.g
- [[Denormal Number]]: Tiny floats below the normal range, with reduced precision
- [[Flush to Zero]]: An FPU mode treating denormal numbers as zero for speed
- [[Rounding Error]]: The small error from storing a value that can't be represented exactly, e.g
- [[Float Equality Trap]]: Comparing floats with == fails on rounding errors; compare against a small tolerance instead
- [[Machine Epsilon]]: The gap between 1.0 and the next larger float (about 1.2e-7 for float)
- [[Binary-Coded Decimal]]: Storing each decimal digit in its own nibble
- [[Gray Code]]: A binary sequence where consecutive values differ in one bit

## Text
- [[Character Encoding]]: The mapping between characters and numbers
- [[ASCII]]: 7-bit character encoding: '0' is 0x30, 'A' is 0x41, 'a' is 0x61
- [[Control Characters]]: ASCII codes 0x00-0x1F and 0x7F: newline, carriage return, tab, null, escape
- [[Line Endings]]: How text marks a new line: LF (\n) on Unix, CR LF (\r\n) on Windows and most serial terminals
- [[Unicode]]: The universal character set: a number (code point) for every character in every script
- [[UTF-8]]: Unicode encoding using 1-4 bytes per character, identical to ASCII for the first 128
- [[Null Terminator]]: The '\0' byte that marks the end of a C string
- [[Hex Dump]]: Showing memory as rows of hex bytes, usually with an ASCII column

## Related
- [[Firmware - Map]]
