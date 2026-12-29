---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Debounce Algorithm

## The idea
Counting or shift-register methods to accept a stable input.

## Why it matters
A mechanical button bounces for a few milliseconds, so one press can look like many edges. A debounce algorithm only accepts a new state after the input has been stable for a set time.

## In our designs
- Two common versions: sample every 1-5 ms from a timer tick and count consecutive equal samples, or shift each sample into a byte and accept when it reads `0x00` or `0xFF`.
- Module 3's button uses an edge interrupt; on real buttons, either debounce in the handler (ignore edges for ~20 ms) or poll from a timer instead.

## Related
- [[Debouncing]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why can one button press toggle the LED several times?
- With 5 ms sampling and an 8-sample shift register, how long must the input be stable?

## My notes


## Sources
- Jack Ganssle, *A Guide to Debouncing*, 2004 (bounce measurements and software methods).
- Module 3 (`03_gpio_uart`) button task.
