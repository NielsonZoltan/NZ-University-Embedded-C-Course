---
tags: [concept, gpio, group-gpio]
status: seed
---
# Pull-Up Resistor

## The idea
Weakly holds a line high when nothing drives it. STM32 pins have internal ones of about 40 kΩ.

A resistor from the line to VDD. When nothing else drives the line, almost no current flows and
the line sits at VDD (logic 1). When a switch, an open-drain output or a button pulls the line to
ground, the resistor limits the current to VDD/R and the line reads 0. "Weak" means it loses to
any real driver.

## Why it matters
- It turns an [[Floating Input|undefined, floating input]] into a defined one.
- It's half of every [[Open-Drain Output|open-drain]] line ([[I2C]], shared interrupt lines): the
  pull-up supplies the high level.
- **Choosing the value** is a trade-off: a smaller resistor gives faster rising edges and better noise
  immunity but wastes more current while the line is low (3.3 V / 10 kΩ = 0.33 mA; 3.3 V / 1 kΩ =
  3.3 mA). Buttons are happy with 10-100 kΩ; I2C typically needs a few kΩ.
- It defines a pin's level while the MCU is in reset or not yet configured, when the internal
  pull-ups are off. Enable lines that must stay inactive at power-up need an external resistor.

## In our designs
- The STM32L412 internal pull-up is selected with `PUPDR = 01` (`GPIO_PULLUP` in HAL). The
  datasheet gives it as about 40 kΩ typical, with a wide min/max spread.
- Module 3's button on PA12 uses the internal pull-up and is wired to ground, so it reads 1 when
  released and 0 when pressed (active low).
- After reset, PA13 (SWDIO) and PA15 have their pull-ups on and PA14 (SWCLK) its pull-down:
  `GPIOA_PUPDR` resets to `0x64000000`.

## Related
- [[Pull-Down Resistor]]
- [[GPIOA_PUPDR]]
- [[Floating Input]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- How much current flows through a 4.7 kΩ pull-up to 3.3 V when the line is held low?
- Why are the internal pull-ups usually too weak for 400 kHz I2C?
- With a pull-up and a button to ground, what does the pin read when the button is pressed?

## My notes


## Sources
- PUPDR encoding: RM0394, GPIO registers ("GPIO port pull-up/pull-down register"); reset value in
  [[GPIOA_PUPDR]] (from `STM32L412.svd`).
- Internal pull-up resistance: STM32L412xx datasheet, I/O port characteristics (R_PU).
- Value trade-off: Horowitz and Hill, *The Art of Electronics* (3rd ed.), digital interfacing
  chapters; general practice.
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
