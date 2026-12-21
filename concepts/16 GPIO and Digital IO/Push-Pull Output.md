---
tags: [concept, gpio, group-gpio]
status: seed
---
# Push-Pull Output

## The idea
Actively drives both high and low.

A push-pull output has two transistors: a P-channel MOSFET from the pin to VDD and an N-channel
MOSFET from the pin to ground. Writing 1 turns on the top one (the pin is pulled up to VDD,
sourcing current); writing 0 turns on the bottom one (the pin is pulled down to ground, sinking
current). Exactly one is on at a time, so the line is driven hard in both directions and edges
are fast.

Compare [[Open-Drain Output]], which has only the bottom transistor.

## Why it matters
- It is the right choice for almost every point-to-point digital output: an LED, a chip select, SPI
  SCK and MOSI, UART TX.
- **Never tie two push-pull outputs together.** If one drives high while the other drives low, a
  near-short flows from VDD to ground through both ([[Bus Contention]]). Shared lines need
  open-drain or tri-state outputs.
- Driven both ways, it needs no pull-up, so there is no static current from a resistor.

## In our designs
- On the STM32L412 a pin is push-pull when its bit in `GPIOx_OTYPER` is 0, the reset value.
  In HAL it's `GPIO_MODE_OUTPUT_PP` or `GPIO_MODE_AF_PP`; in LL, `LL_GPIO_OUTPUT_PUSHPULL`.
- The course LED on PB3 is a push-pull output (module 4's LL example sets it explicitly).
- UART TX and SPI pins configured by CubeMX are AF push-pull; I2C pins are the exception
  (AF open-drain).

## Related
- [[Open-Drain Output]]
- [[GPIOA_OTYPER]]
- [[Bus Contention]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Draw the two transistors of a push-pull output and say which is on when the output is 1.
- What happens if two push-pull outputs on one wire disagree?
- Which OTYPER value selects push-pull, and is it the reset default?

## My notes


## Sources
- Output driver structure and OTYPER: RM0394, GPIO functional description (I/O port bit
  structure) and GPIO registers.
- HAL/LL constants: ST STM32L4 HAL and LL drivers, UM1884.
- Module 4 LL example: [04_timers_interrupts/examples/led_toggle_ll.c](../../04_timers_interrupts/examples/led_toggle_ll.c)
