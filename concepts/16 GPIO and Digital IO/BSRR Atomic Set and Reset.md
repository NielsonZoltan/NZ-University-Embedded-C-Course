---
tags: [concept, gpio, group-gpio]
status: seed
---
# BSRR Atomic Set and Reset

## The idea
Writing GPIOx BSRR sets or resets pins in one write, with no read-modify-write and so no race with interrupts.

`GPIOx_BSRR` is a 32-bit, **write-only** register:

- bits 0-15 (`BS0`..`BS15`): writing 1 to bit *n* sets pin *n* high;
- bits 16-31 (`BR0`..`BR15`): writing 1 to bit *n*+16 resets pin *n* low;
- writing 0 to any bit does nothing; if both the set and reset bit of one pin are 1, set wins.

The STM32L4 also has `GPIOx_BRR`, whose bits 0-15 reset pins (the same as BSRR's upper half).

```c
GPIOB->BSRR = (1u << 3);                    // PB3 high
GPIOB->BSRR = (1u << (3 + 16));             // PB3 low
GPIOB->BSRR = (1u << 0) | (1u << (1 + 16)); // PB0 high and PB1 low, in the same instant
```

## Why it matters
`GPIOB->ODR |= (1u << 3);` compiles to read ODR, OR, write ODR: three steps. If an interrupt runs
between the read and the write and changes another pin of port B, the final write puts the old
value back and the interrupt's change is lost (a [[Race Condition]] on a
[[Read-Modify-Write]]). A single store to BSRR touches only the pins whose bits are 1, so there is
nothing to interrupt.

It also changes several pins of one port at exactly the same moment, which matters for parallel
buses and for driving H-bridges or LED matrices without glitches.

## In our designs
- `HAL_GPIO_WritePin()` in the STM32L4 HAL writes `BSRR` to set and `BRR` to reset; `LL_GPIO_SetOutputPin()`
  and `LL_GPIO_ResetOutputPin()` do the same, so all of them are safe with interrupts.
- Toggling is different: a toggle must know the current state. Check how your HAL/LL version
  implements `HAL_GPIO_TogglePin` / `LL_GPIO_TogglePin` (read `ODR`, then write) before calling it on a
  port that interrupts also modify.
- Module 3's button callback toggles PB3 from inside an interrupt; that's fine as long as the main
  loop doesn't also write port B with a read-modify-write.

## Related
- [[GPIOA_BSRR]]
- [[Read-Modify-Write]]
- [[Race Condition]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- What single BSRR value sets PA2 and clears PA5?
- Why is `GPIOA->ODR |= mask;` unsafe if an ISR also writes port A, while `GPIOA->BSRR = mask;` is safe?
- What do you read back from BSRR?

## My notes


## Sources
- BSRR and BRR bit definitions, set priority: RM0394, GPIO registers ("GPIO port bit set/reset
  register", "GPIO port bit reset register"); write-only access in [[GPIOA_BSRR]] (from `STM32L412.svd`).
- HAL/LL implementations: `stm32l4xx_hal_gpio.c`, `stm32l4xx_ll_gpio.h` (ST STM32L4 HAL/LL), UM1884.
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
