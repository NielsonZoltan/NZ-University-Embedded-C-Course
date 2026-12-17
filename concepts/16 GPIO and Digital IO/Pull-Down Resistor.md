---
tags: [concept, gpio, group-gpio]
status: seed
---
# Pull-Down Resistor

## The idea
Weakly holds a line low when nothing drives it.

The mirror image of a [[Pull-Up Resistor]]: a resistor from the line to ground. With nothing
driving it, the line reads 0; a switch or output that connects it to VDD makes it read 1, with
the resistor limiting the current to VDD/R.

## Why it matters
- **Active-high inputs**: a button wired to VDD needs a pull-down so it reads 0 when released.
- **Safe power-up states**: an MCU pin is high-impedance during reset and until your code
  configures it. A gate driver, a MOSFET switching a motor or heater, or an enable line that must
  stay off until firmware is ready needs an **external** pull-down to hold it off; the internal one
  isn't active until software turns it on.
- Pull-up or pull-down is a design choice: pick the one that makes the "nothing connected" or
  "MCU in reset" state the safe state.

## In our designs
- On the STM32L412 the internal pull-down is `PUPDR = 10` (`GPIO_PULLDOWN` in HAL); `11` is reserved.
  Its value is in the datasheet's I/O characteristics, similar to the pull-up's (tens of kΩ).
- The debug clock PA14 (SWCLK) comes out of reset with its pull-down enabled (`GPIOA_PUPDR` reset
  value `0x64000000`).
- Module 3 uses a pull-up instead, because its button goes to ground.

## Related
- [[Pull-Up Resistor]]
- [[Floating Input]]
- [[GPIOA_PUPDR]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- A button connects a pin to 3.3 V. Which pull do you need, and what does the pin read when released?
- Why can't an internal pull-down keep a motor driver off during reset?
- What does `PUPDR = 11` mean on the STM32L4?

## My notes


## Sources
- PUPDR encoding: RM0394, GPIO registers ("GPIO port pull-up/pull-down register"); reset value in
  [[GPIOA_PUPDR]] (from `STM32L412.svd`).
- Internal pull-down resistance: STM32L412xx datasheet, I/O port characteristics (R_PD).
- Power-up state advice: general practice, not checked against a source.
