---
tags: [concept, stm32, group-chips-and-boards]
status: seed
---
# STM32 Naming

## The idea
STM32L412KB: L = low power, 4 = series (Cortex-M4), 12 = line, K = 32 pins, B = 128 KiB flash.

## Why it matters
The part number encodes the family, core, line, pin count, flash size, package and temperature range, so you can read capabilities off it. STM32L412KBU6: L4 = low-power Cortex-M4 series, 12 = line, K = 32 pins, B = 128 KiB flash, U = UFQFPN package, 6 = -40 to 85 C.

## In our designs
- When ordering or swapping parts, compare every letter: a different package letter is a different footprint.
- The datasheet's ordering-information section decodes each field.

## Related
- [[STM32]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Decode STM32L412KBU6 field by field.
- Two parts differ only in the package letter. Can you swap them on the same PCB?

## My notes


## Sources
- ST, *STM32L412x8 STM32L412xB datasheet* (st.com product page, Documentation tab).

