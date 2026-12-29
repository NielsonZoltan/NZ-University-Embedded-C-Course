---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Tokeniser

## The idea
Splitting input into words or symbols.

## Why it matters
A tokeniser splits input into words, numbers and symbols before parsing. Doing it as a separate step keeps the parser simple and makes bad input easier to reject.

## In our designs
- For a command line, split in place on spaces into a fixed-size `argv[]` array with a maximum count; don't use `strtok` from more than one context, because it keeps hidden state (use a version that takes a state pointer).
- Reject input with more tokens than `argv` can hold instead of silently dropping them.

## Related
- [[String Parsing]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why is `strtok` unsafe to use from both an ISR and the main loop?
- What should happen when a command has more tokens than your `argv` array?

## My notes


## Sources
- `strtok` keeps internal state between calls: ISO/IEC 9899:2011 7.24.5.8.
