---
tags: [concept, stm32, group-chips-and-boards]
status: seed
---
# NUCLEO-L412KB

## The idea
ST's 32-pin Nucleo board for the STM32L412KB, with an on-board ST-LINK and virtual COM port.

## Why it matters
The course board: an STM32L412KBU6 in a Nucleo-32 layout with an on-board ST-LINK for flashing, debugging and a USB virtual COM port, so a single USB cable is all you need. Its pin numbering follows the Arduino Nano header, so map labels to STM32 pins with UM1956.

## In our designs
- User LED LD3 is on PB3; the virtual COM port is wired to USART2.
- Some header pins are tied together through solder bridges; check UM1956 before using two Arduino pins that share a signal.
- Board schematic and jumper settings are in UM1956.

## Related
- [[ST-LINK]]
- [[Pinout]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Which pin drives the user LED on the NUCLEO-L412KB?
- Which document maps the board's Arduino Nano pin labels to STM32 pins?

## My notes


## Sources
- ST UM1956, *STM32 Nucleo-32 boards user manual*.

