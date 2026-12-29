---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Algorithm

## The idea
A step-by-step procedure for solving a problem.

## Why it matters
Firmware runs on a fixed clock with fixed RAM, so the steps you pick decide whether a job fits in its time slot. Writing the procedure down first (inputs, steps, the end condition) is also how you find the input that breaks it.

## In our designs
- On the L412 at 80 MHz, a loop that does 1,000 steps per received byte is fine at 9600 baud and too slow at 1 Mbaud: estimate cost per item before choosing.
- Prefer a simple algorithm you can test over a clever one, until a measurement says otherwise.

## Related
- [[Big O Notation]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What three things should a written algorithm state?
- A routine runs once per UART byte at 115200 baud. Roughly how many microseconds does it have per byte?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), ch. 1 (the role of algorithms).
