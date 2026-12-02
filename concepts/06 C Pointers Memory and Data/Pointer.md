---
tags: [concept, c-memory, group-pointers]
status: seed
---
# Pointer

## The idea
A variable holding a memory address.

```c
int  x = 5;
int *p = &x;     // p holds the address of x       (& = "address of")
*p = 7;          // write through p: x is now 7    (* = "the thing at")
int a[3];
int *q = a;      // q points at a[0]
q[2] = 1;        // same as *(q + 2) = 1, same as a[2] = 1
```

The pointer's type says what lives at the address, which tells the compiler how many bytes to
read and how far `p + 1` moves ([[Pointer Arithmetic]]: `p + 1` on an `int *` moves 4 bytes on the
STM32). `NULL` means "points at nothing"; dereferencing it is [[Undefined Behaviour]].

`const` placement, read right to left:
- `const uint8_t *p`: pointer to const data. You can move `p`, not change `*p`.
- `uint8_t *const p`: const pointer. You can change `*p`, not move `p`.

## Why it matters
On a microcontroller, pointers aren't an abstract feature: **hardware registers are memory
addresses**, and C talks to the hardware by writing through pointers. Pointers are also how
functions change their caller's data ([[Pass by Value]]), how buffers get passed to drivers, and
how callbacks work (function pointers).

## In our designs
- `GPIOB->ODR` is a pointer in disguise: `GPIOB` is `((GPIO_TypeDef *) GPIOB_BASE)`, a struct
  pointer to a fixed address, and `->ODR` is one register in it (see [[Memory-Mapped Register]]).
- Module 1 exercise 3 walks an array with `*(ptr + i)`; Module 2 exercise 2 covers `const`
  placement, pointers to pointers and callbacks.
- On the STM32 a pointer is 4 bytes; on your 64-bit PC it's 8.

## Related
- [[Address-of Operator]]
- [[Dereference]]
- [[Pointer Arithmetic]]
- [[C Pointers Memory and Data - Index]]

## Check yourself
- If `uint32_t *p = (uint32_t *)0x20000000;`, what address is `p + 3`?
- Read aloud: `const uint8_t *p` and `uint8_t *const p`. Which can be moved?
- What does `arr[i]` mean in terms of pointers?

## My notes


## Sources
- Pointer types, `&` and `*`: ISO/IEC 9899:2011 (C11) 6.5.3.2; array subscripting `E1[E2]` is `(*((E1)+(E2)))`: C11 6.5.2.1; pointer arithmetic: C11 6.5.6.
- `GPIOB` definition: ST `stm32l412xx.h`.
- Module 2 exercise 2: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
