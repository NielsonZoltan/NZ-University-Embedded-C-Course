---
tags: [concept, gpio, group-gpio]
status: seed
---
# Open-Drain Output

## The idea
Only pulls low; a pull-up makes the high. Lets several devices share a line.

An open-drain output has just the bottom transistor (an N-channel MOSFET to ground). Writing 0
turns it on and pulls the line low. Writing 1 turns it off and lets go of the line; a
[[Pull-Up Resistor]] then pulls it high. Compare a [[Push-Pull Output]], which drives actively
both ways.

Because nobody ever drives the line high, any number of open-drain outputs can share one wire:
the line is low if **any** of them pulls it low (a [[Wired-AND]] of the active-high levels).

## Why it matters
- [[I2C]] depends on it: SDA and SCL are open-drain so the master and slaves can all pull low
  (ACK bits, clock stretching) without fighting.
- Shared fault or interrupt lines ("any of these chips is unhappy") are open-drain plus one
  pull-up.
- It lets a 3.3 V MCU signal into a 5 V or 1.8 V circuit, if the pin tolerates the voltage the
  pull-up is tied to (check the datasheet for "FT" pins).
- The rising edge is slow: it's the pull-up resistor charging the line's capacitance (an
  [[RC Circuit]]). Smaller resistor = faster edge but more current when low.

## In our designs
- On the STM32L412, a pin is open-drain when its bit in `GPIOx_OTYPER` is 1
  (`GPIO_MODE_OUTPUT_OD` or `GPIO_MODE_AF_OD` in HAL). CubeMX sets I2C pins to AF open-drain for you.
- Module 5 notes that I2C needs pull-ups. The internal pull-ups (around 40 kΩ) are usually too weak
  for 100/400 kHz I2C; boards normally fit external ones (a few kΩ).

## Related
- [[Wired-AND]]
- [[I2C]]
- [[Pull-Up Resistor]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- You write 1 to an open-drain pin with no pull-up. What level do you see on the scope?
- Why can two open-drain outputs share a wire, but two push-pull outputs can't?
- If an I2C line's rising edges look like slow curves, what would you change?

## My notes


## Sources
- GPIO output type register OTYPER and internal pull-up values: RM0394 (GPIO section) and the STM32L412xx datasheet electrical characteristics.
- I2C open-drain requirement: NXP UM10204 I2C-bus specification.
- Module 5: [05_spi_i2c/README.md](../../05_spi_i2c/README.md)
