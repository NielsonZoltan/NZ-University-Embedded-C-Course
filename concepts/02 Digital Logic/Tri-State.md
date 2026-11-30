---
tags: [concept, logic, group-signals]
status: seed
---
# Tri-State

## The idea
A third output state, high impedance: the output is effectively disconnected so another device can drive the line.

A normal output is always driving: either pulling the line to the supply (1) or to ground (0). A
tri-state output adds "Hi-Z" (high impedance), where both of its transistors are off and the pin
neither pulls up nor down. An enable input picks between "drive" and "let go".

## Why it matters
- Several chips can share one wire (a bus) if only one drives it at a time and the rest are
  Hi-Z. If two drive at once, one pulling high and one pulling low, you get [[Bus Contention]]: a
  short through two outputs, heat, and a garbage level.
- A Hi-Z line nobody drives "floats": it picks up noise and reads as random 0s and 1s. It needs
  a pull-up or pull-down resistor to have a defined level.

## In our designs
- Every STM32 GPIO is Hi-Z after reset (analog or input mode), which is why the board doesn't do
  anything odd before your code configures the pins.
- On SPI, MISO is shared by several slaves; each slave puts MISO into Hi-Z when its chip select is
  inactive.
- A GPIO set to input mode is effectively a tri-stated pin you're listening to.

## Related
- [[Bus Contention]]
- [[Open-Drain Output]]
- [[Digital Logic - Index]]

## Check yourself
- What do you measure on a floating input with a high-impedance meter, and why is it meaningless?
- Why must only one SPI slave drive MISO at a time?
- How is tri-state different from [[Open-Drain Output|open-drain]]?

## My notes


## Sources
- GPIO reset state of the STM32L412: RM0394, GPIO section (reset values of GPIOx_MODER).
- Tri-state and bus contention: general practice, not checked against a source.
