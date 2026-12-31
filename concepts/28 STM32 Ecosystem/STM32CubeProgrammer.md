---
tags: [concept, stm32, group-software]
status: seed
---
# STM32CubeProgrammer

## The idea
ST's tool for flashing, option bytes and reading memory over ST-LINK, UART or USB.

## Why it matters
The standalone tool for flashing, erasing, reading memory and editing option bytes, over ST-LINK, UART bootloader or USB DFU. It is what you use when the IDE can't connect: mass erase, connect under reset, or fix option bytes.

## In our designs
- A board that won't connect after firmware disabled SWD or entered low power: use 'Connect under reset' and erase.
- Option bytes (read protection, BOR level, boot settings) are set here; RDP level 2 is permanent.

## Related
- [[Option Bytes]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- How do you recover a board whose firmware turns off the SWD pins at start-up?
- Why must you be careful with the RDP option byte?

## My notes


## Sources
- ST UM2237, *STM32CubeProgrammer software description*.

