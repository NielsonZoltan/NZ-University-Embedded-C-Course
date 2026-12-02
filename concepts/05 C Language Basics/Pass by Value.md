---
tags: [concept, c, group-functions]
status: seed
---
# Pass by Value

## The idea
C copies arguments into parameters, so a function can't change the caller's variable unless given a pointer.

```c
void try_to_change(int v)   { v = 99; }      // changes its own copy
void really_change(int *v)  { *v = 99; }     // changes the caller's variable

int x = 1;
try_to_change(x);   // x is still 1
really_change(&x);  // x is now 99
```

Everything is passed by value in C, including pointers: `really_change` gets a *copy of the
address*, and uses it to reach the original. So if a function needs to move the caller's pointer
itself, it needs a pointer to the pointer (`int **`).

Structs are copied whole. Arrays are the apparent exception: they [[Array Decay|decay]] to a
pointer, so the function gets the address of the first element, not a copy.

## Why it matters
- "I set it in the function but it didn't change" is this, every time.
- Passing a large struct by value copies it onto the [[Stack]], which costs time and stack space
  on an MCU with a few kB of RAM. Pass `const struct foo *` instead.
- Returning multiple results in C means passing pointers for the outputs.

## In our designs
- Module 1 exercise 5 passes `PinConfig cfg` by value: fine, it's 8 bytes and only read.
- Module 2 exercise 2 is built around this: `try_to_change`, `really_change`, and `point_at_b`
  (which moves a pointer through `&p`).
- HAL functions take a handle pointer (`UART_HandleTypeDef *huart`) so they can update its state.

## Related
- [[Pass by Pointer]]
- [[C Language Basics - Index]]

## Check yourself
- Write `void swap(int *a, int *b)` and explain why `swap(int a, int b)` can't work.
- When should a struct parameter be `const struct foo *` rather than `struct foo`?
- How would a function make the caller's `uint8_t *p` point somewhere else?

## My notes


## Sources
- Arguments are assigned to parameters (copied): ISO/IEC 9899:2011 (C11) 6.5.2.2 paragraph 4.
- Module 2 exercise 2: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
