---
tags: [concept, gpio, group-inputs]
status: seed
---
# Debouncing

## The idea
Filtering the rapid on-off bounce of a mechanical switch (1-20 ms) in hardware or software.

When metal contacts close or open they physically bounce, making and breaking contact several
times before settling. On a scope, one press looks like a burst of pulses over a few milliseconds
(the time varies a lot between switch types, and with age). A fast microcontroller sees every one
of those edges.

Two families of fix:

- **Hardware**: an RC low-pass filter slows the edges so the bounces never cross the threshold,
  followed by a [[Schmitt Trigger]] input so the slow edge gives one clean transition. Dedicated
  debouncer chips also exist.
- **Software**: accept a new state only after the input has stayed the same for some milliseconds
  ([[Software Debounce]]).

## Why it matters
Without it, one press counts as several: a menu skips items, a toggle turns on and straight off
again, a counter jumps by three. With an edge interrupt, bounce also means a burst of interrupts
per press.

## In our designs
- Module 3 task 2 toggles the LED straight from `HAL_GPIO_EXTI_Callback()` with **no debouncing**,
  so with a bouncy button the LED sometimes ends up unchanged (an even number of toggles). That's a
  good thing to see once, on a scope or logic analyser, before adding a fix.
- STM32 digital inputs already have a Schmitt trigger, so hardware debouncing needs only an RC
  filter on the board; software debouncing needs nothing extra.

## Related
- [[Push Button]]
- [[Schmitt Trigger]]
- [[Software Debounce]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Why can one button press toggle an LED an even number of times?
- What two parts make up a typical hardware debouncer, and what does each do?
- How would you measure how long your button bounces?

## My notes


## Sources
- Switch bounce measurements and debounce techniques: Jack Ganssle, "A Guide to Debouncing"
  (ganssle.com, 2004; revised 2008).
- RC plus Schmitt trigger: Horowitz and Hill, *The Art of Electronics* (3rd ed.).
- STM32 input Schmitt trigger: RM0394, GPIO functional description (I/O port bit structure).
- Module 3 callback: [03_gpio_uart/examples/button_interrupt.c](../../03_gpio_uart/examples/button_interrupt.c)
