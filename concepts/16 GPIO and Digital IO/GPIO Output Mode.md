---
tags: [concept, gpio, group-gpio]
status: seed
---
# GPIO Output Mode

## The idea
The pin is driven from the output data register (ODR).

With `MODER = 01` the output buffer is on and bit *n* of `GPIOx_ODR` sets the pin's level. The buffer
is [[Push-Pull Output|push-pull]] or [[Open-Drain Output|open-drain]] (`OTYPER`), with an edge rate
set by [[GPIO Output Speed|OSPEEDR]].

The input path stays on in output mode, so `IDR` shows the **actual** pin level while `ODR` shows
what you **asked for**. Usually they agree; when they don't, something outside is fighting the pin
(a short, an open-drain line with no pull-up, too much load).

Three ways to change an output:

```c
GPIOB->ODR |= (1u << 3);        // read-modify-write: not interrupt-safe
GPIOB->BSRR = (1u << 3);        // set PB3 in one write (atomic)
GPIOB->BSRR = (1u << (3 + 16)); // reset PB3 in one write (atomic)
```

## Why it matters
- `ODR |= ...` is a read-modify-write. If an interrupt changes another pin of the same port between
  the read and the write, that change is lost. [[BSRR Atomic Set and Reset|BSRR]] avoids this.
- Set the level you want **before** switching a pin to output (write ODR/BSRR first, then MODER),
  so the pin doesn't glitch to the wrong level for a moment. This matters for chip selects and
  enable lines.
- A GPIO output is a logic signal, not a power supply: a few mA at most (see [[Drive Strength]]).

## In our designs
- PB3 (LD3) is a push-pull output, low speed, no pull: exactly what module 4's LL example sets up
  with `LL_GPIO_SetPinMode`, `SetPinOutputType`, `SetPinPull` and `SetPinSpeed`.
- `HAL_GPIO_WritePin()` on the STM32L4 writes `BSRR` (set) or `BRR` (reset), so it doesn't
  read-modify-write `ODR`.

## Related
- [[GPIOA_ODR]]
- [[Push-Pull Output]]
- [[BSRR Atomic Set and Reset]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- You set PA0 high in `ODR`, but `IDR` bit 0 reads 0. Give two possible causes.
- Why write the output level before changing MODER to output?
- Rewrite `GPIOA->ODR &= ~(1u << 7);` so that it is interrupt-safe.

## My notes


## Sources
- Output configuration, ODR, and input sampling in output mode: RM0394, GPIO functional description
  ("Output configuration").
- `HAL_GPIO_WritePin` implementation: `stm32l4xx_hal_gpio.c` (ST STM32L4 HAL), see
  [[HAL_GPIO_WritePin]].
- Module 4 LL example: [04_timers_interrupts/examples/led_toggle_ll.c](../../04_timers_interrupts/examples/led_toggle_ll.c)
