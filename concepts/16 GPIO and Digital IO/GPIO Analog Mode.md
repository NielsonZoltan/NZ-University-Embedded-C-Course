---
tags: [concept, gpio, group-gpio]
status: seed
---
# GPIO Analog Mode

## The idea
Disconnects the digital input: for ADC pins and to save power on unused pins. The STM32L4 reset default.

With `MODER = 11` the pin's digital circuitry is switched off: the output buffer is disabled, the
[[Schmitt Trigger]] input is disabled (so `IDR` reads 0 for that pin), and the pull-up/pull-down
resistors are disconnected. What's left is a direct path from the pad to the analog peripherals
such as the [[ADC]] or comparators.

## Why it matters
- **ADC inputs need it.** A digital input stage on an analog pin adds leakage and switching noise to
  the measurement.
- **Lowest power for unused pins.** A digital input sitting at an in-between voltage can draw
  current through its input stage ([[Floating Pin Power Drain]]). In analog mode there is no input
  stage to draw it, so a floating, unused pin costs nothing. ST recommends analog mode for unused
  pins.
- On the STM32L4, analog is the **reset** mode of most pins. Code that assumes pins come out of reset
  as inputs (true on some older STM32 families) reads zeros from them.

## In our designs
- STM32L412 reset values `GPIOA_MODER = 0xABFFFFFF` and `GPIOB_MODER = 0xFFFFFEBF`: every pin is
  analog (`11`) except the five debug pins PA13, PA14, PA15, PB3 and PB4.
- Module 6 (ADC) needs the input pin in analog mode; CubeMX does that when you assign an `ADC1_INx`
  signal to the pin.
- The STM32L412's GPIO register list (see [[STM32L412 GPIOA]]) has no `ASCR` register, so
  `LL_GPIO_EnablePinAnalogControl()`, which exists in the L4 LL driver for parts that have it, does
  not apply here.

## Related
- [[ADC]]
- [[Floating Pin Power Drain]]
- [[GPIO Mode]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- What does `IDR` read for a pin in analog mode, and why?
- Why does an unused pin in analog mode use less power than one in input mode with no pull?
- After reset, which GPIOB pins on the STM32L412 are *not* analog?

## My notes


## Sources
- Analog configuration (input buffer and pulls disabled, IDR reads 0): RM0394, GPIO functional
  description ("Analog configuration").
- Reset values: [[GPIOA_MODER]], [[GPIOB_MODER]] (from `STM32L412.svd`).
- Unused pins in analog mode: ST AN4899 (STM32 GPIO configuration for hardware settings and
  low-power consumption).
- Module 6: [06_adc_dac/README.md](../../06_adc_dac/README.md)
