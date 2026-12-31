---
tags: [concept, stm32, group-software]
status: seed
---
# STM32CubeMX

## The idea
ST's graphical tool for pins, clocks and peripheral setup that generates initialisation code.

## Why it matters
CubeMX turns pin, clock and peripheral choices into initialisation code and checks conflicts, such as two peripherals on one pin or an impossible clock tree. It saves time, but it regenerates files, so your code must stay inside the USER CODE sections.

## In our designs
- The clock tree view is the easiest way to get the L412 to 80 MHz from MSI or HSI with the PLL.
- Keep your own code in separate files or between `/* USER CODE BEGIN */` markers; anything else is lost on regenerate.

## Related
- [[Code Generation]]
- [[User Code Sections]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What happens to code written outside the USER CODE markers when you regenerate?
- Name two conflicts CubeMX catches for you.

## My notes


## Sources
- ST UM1718, *STM32CubeMX for STM32 configuration and initialization C code generation*.

