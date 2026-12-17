---
tags: [concept, gpio, group-gpio]
status: seed
---
# Pinout

## The idea
Which signal is on which pin of a package or board.

There are two pinouts to keep apart:

- **Chip pinout** (datasheet): which port/pin or supply sits on each package pin number, plus its
  I/O structure (for example [[Five-Volt Tolerant Pin|FT]]) and its possible alternate functions.
- **Board pinout** (board user manual): which chip pin reaches each header pin, LED, button or
  on-board chip, and through which jumpers or [[Solder Bridge|solder bridges]].

## Why it matters
Wiring a sensor to a board needs both: the board pinout tells you which header pin is PA9, and
the chip pinout tells you whether PA9 can be a UART TX and whether it tolerates 5 V. Getting this
wrong is the most common reason a first breadboard circuit doesn't work, and occasionally the
reason a pin gets damaged.

## In our designs
- The NUCLEO-L412KB pinout is in UM1956 (Nucleo-32 boards): it maps the Arduino Nano-style labels
  (D0..D13, A0..A7) to STM32 pins and shows what the board itself uses, such as LD3 on PB3 and the
  ST-LINK's SWD and virtual COM port pins.
- The chip pinout and alternate function tables are in the STM32L412xx datasheet; STM32CubeMX
  shows the same information graphically for the exact part.
- Module 3's button goes on PA12; check on the board pinout which header pin that is before wiring.

## Related
- [[Pin Multiplexing]]
- [[NUCLEO-L412KB]]
- [[Pin Naming]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Which document tells you which header pin of the Nucleo is PA12, and which tells you whether
  PA12 is 5 V tolerant?
- What is the difference between a package pin number and a port/pin name?
- Why might a header pin be connected to two STM32 pins at once?

## My notes


## Sources
- Board pinout, LD3, solder bridges: UM1956 (STM32 Nucleo-32 boards user manual).
- Chip pinout, I/O structure and AF tables: STM32L412xx datasheet, "Pinouts and pin description".
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
