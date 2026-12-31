---
tags: [concept, stm32, group-software]
status: seed
---
# Middleware

## The idea
Higher-level stacks shipped with Cube: USB device, FatFS, FreeRTOS, TouchSensing.

## Why it matters
Middleware is the larger software ST ships ready-made on top of HAL: USB device and host stacks, FatFS, FreeRTOS, touch sensing. Writing a USB stack yourself is months of work; the cost is learning someone else's code, its RAM use and its licence.

## In our designs
- Find it in the Cube package under `Middlewares/ST` and `Middlewares/Third_Party`, and enable it in CubeMX.
- Check each component's licence file before shipping it.

## Related
- [[STM32Cube Firmware Package]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Name three middleware components in the STM32CubeL4 package.
- Why check the licence of each middleware component?

## My notes


## Sources
- ST, *STM32CubeL4* firmware package release notes and `Drivers/`, `Middlewares/`, `Projects/` folders.

