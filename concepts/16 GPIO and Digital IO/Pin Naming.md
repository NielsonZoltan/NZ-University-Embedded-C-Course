---
tags: [concept, gpio, group-gpio]
status: seed
---
# Pin Naming

## The idea
STM32 pins are named by port and number: PA5 is port A, pin 5.

The name `Pxn` tells you exactly which registers to touch: port `x` (`GPIOx`), bit `n`. So PB3 is
`GPIOB`, bit 3, and `GPIO_PIN_3` in HAL is simply the mask `1 << 3`.

A pin has **three** kinds of name, and you'll see all three:

| Name | Example | Where it comes from |
|---|---|---|
| Port/pin | PB3 | the chip: what you write in code |
| Package pin number | e.g. pin 26 | the chip package: what the PCB layout uses |
| Board label | D13, A2, "LD3" | the board: silk-screen and its user manual |

## Why it matters
Mixing these up is a classic first-week bug: an Arduino-style label like "D13" is not port D pin 13.
Always translate the board label to the port/pin name using the board's user manual before writing
code, and use the package pin number only when reading a schematic or PCB.

## In our designs
- The NUCLEO-L412KB's green LED (LD3) is on **PB3**, which module 3 toggles with
  `HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_3)`.
- Module 3's button is wired to **PA12**, so `GPIO_Pin == GPIO_PIN_12` in the EXTI callback.
- The Nucleo-32 boards use Arduino Nano-style labels (D0..D13, A0..A7); UM1956 maps them to STM32
  pins.

```c
// PB3:  port B -> GPIOB,  pin 3 -> GPIO_PIN_3 == (1u << 3) == 0x0008
HAL_GPIO_WritePin(GPIOB, GPIO_PIN_3, GPIO_PIN_SET);
```

## Related
- [[GPIO Port]]
- [[Pinout]]
- [[NUCLEO-L412KB]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Which register and bit control PC14?
- What is the value of `GPIO_PIN_12` in hex?
- A tutorial says "connect the LED to D9". What do you need before you can write the code?

## My notes


## Sources
- `GPIO_PIN_x` definitions: `stm32l4xx_hal_gpio.h` (ST STM32L4 HAL), see [[HAL GPIO Driver]].
- LD3 on PB3 and Arduino label mapping: UM1956 (STM32 Nucleo-32 boards user manual), LED and
  connector pinout sections.
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
