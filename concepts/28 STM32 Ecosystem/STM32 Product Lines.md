---
tags: [concept, stm32, group-chips-and-boards]
status: seed
---
# STM32 Product Lines

## The idea
F (mainstream), G (general), L (low power), U (ultra-low-power), H (high performance), W (wireless), C (entry).

## Why it matters
Knowing the lines tells you where to look when a project outgrows a part: L and U for battery life, G and F for general use, H for speed, W for radio, C for low cost. Peripherals and HAL calls are similar across lines, so moving between them is mostly a matter of clocks, pins and memory.

## In our designs
- The course's L4 is a low-power line; code moves most easily to other STM32 lines with the same core (Cortex-M4: F3, F4, G4, L4).

## Related
- [[STM32]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Which STM32 line would you look at first for a coin-cell product, and which for a 400 MHz DSP job?
- What changes most when you port code between STM32 lines?

## My notes


## Sources
- ST, *STM32 32-bit Arm Cortex MCUs* portfolio page (st.com).

