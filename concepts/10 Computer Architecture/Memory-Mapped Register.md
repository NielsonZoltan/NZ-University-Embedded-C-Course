---
tags: [concept, architecture, group-memory]
status: seed
---
# Memory-Mapped Register

## The idea
A hardware register at a fixed address, read and written through a volatile pointer.

Peripherals don't need special instructions: their control and status registers sit at
addresses in the [[Memory Map]], and the CPU uses ordinary loads and stores. Writing to
`0x48000414` doesn't store a number in RAM; it sets the output pins of GPIOB.

Three ways to write the same thing, from rawest to how ST does it:

```c
// 1. Raw address
*(volatile uint32_t *)0x48000414u |= (1u << 3);

// 2. A named pointer macro
#define GPIOB_ODR  (*(volatile uint32_t *)0x48000414u)
GPIOB_ODR |= (1u << 3);

// 3. CMSIS: a struct laid over the peripheral's base address
GPIOB->ODR |= GPIO_ODR_OD3;     // GPIOB = (GPIO_TypeDef *)GPIOB_BASE
```

## Why it matters
- **`volatile` is essential**: hardware changes status bits on its own, and writes have side
  effects, so the compiler must not cache or drop accesses ([[volatile]]).
- Registers aren't always plain memory. Some bits are read-only, some are "write 1 to clear"
  (rc_w1), some clear when read, and some registers (like GPIO BSRR) are write-only. Reading the
  register description in the reference manual before using it is not optional.
- Access width can matter: some peripherals require 32-bit accesses only.

## In our designs
- Module 8 task 1 rewrites the HAL blink "using CMSIS direct register access", i.e. this.
- `GPIOB->BSRR = GPIO_BSRR_BS3;` sets PB3 in one write, with no read-modify-write, so it's safe
  against interrupts (see [[Atomic Operation]]).
- Every register and field has a generated reference note, e.g. [[STM32L412 Register Map]].

## Related
- [[Memory-Mapped I O]]
- [[volatile]]
- [[Pointer to Register]]
- [[Computer Architecture - Index]]

## Check yourself
- Why must the pointer in example 1 be `volatile`?
- What does "rc_w1" mean in RM0394, and why would `SR |= FLAG` on such a register be a bug?
- Why is writing BSRR safer than `ODR |= mask` when interrupts also touch the port?

## My notes


## Sources
- GPIOB base `0x48000400`, ODR offset `0x14`, BSRR, register access types (rc_w1 etc.): RM0394, GPIO registers and "List of abbreviations for registers".
- `GPIO_TypeDef`, `GPIOB`, `GPIO_ODR_OD3`: ST `stm32l412xx.h`.
- Module 8: [08_hal_ll_cmsis/README.md](../../08_hal_ll_cmsis/README.md)
