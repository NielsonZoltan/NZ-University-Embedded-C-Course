---
tags: [concept, gpio, group-gpio]
status: seed
---
# Floating Input

## The idea
An input with nothing driving it and no pull: reads random values and picks up noise.

A CMOS input has a very high impedance (it draws almost no current), so with nothing connected the
smallest leakage or capacitive coupling sets its voltage. A finger nearby, a neighbouring trace
switching, or mains hum is enough to move it across the logic threshold. The pin then reads 0 or 1
unpredictably.

## Why it matters
- **Wrong readings**: a button input without a pull resistor appears to press itself.
- **Wasted power**: an input sitting near the middle of the supply can turn both transistors of
  the input stage partly on, so current flows straight through them. On a low-power design a few
  floating pins can noticeably raise sleep current (see [[Floating Pin Power Drain]]).
- **Spurious interrupts**: a floating pin with an EXTI enabled can fire continuously.
- Fix it with a driver, a [[Pull-Up Resistor|pull-up]] or [[Pull-Down Resistor|pull-down]] (internal
  or external), or, for an unused pin, by putting it in [[GPIO Analog Mode|analog mode]], which turns
  the digital input off entirely.

## In our designs
- Module 3 sets the button pin to pull-up precisely so it never floats when the button is released.
- On the STM32L4 most pins reset to analog mode, so an unused pin doesn't float digitally unless your
  code switches it to input without a pull. Leave unused pins analog (CubeMX has an option to set
  all free pins to analog).

## Related
- [[Pull-Up Resistor]]
- [[GPIO Analog Mode]]
- [[Floating Pin Power Drain]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Why does a floating input read differently when you touch it?
- How can a floating input increase current consumption?
- Name three ways to stop a pin from floating.

## My notes


## Sources
- Unused pins and low-power GPIO configuration: ST AN4899 (STM32 GPIO configuration for hardware
  settings and low-power consumption).
- Input stage behaviour: RM0394, GPIO functional description; general CMOS practice.
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
