---
tags: [concept, stm32, group-documents]
status: seed
---
# Datasheet (STM32)

## The idea
The chip-specific document: pinout, electrical characteristics, package, alternate functions.

## Why it matters
The datasheet is the chip-specific document: which pins a package has, which alternate functions each pin carries, the electrical limits (supply range, pin current, ADC accuracy) and the package drawing. The reference manual covers a whole series and doesn't know your package, so pin and electrical questions go here.

## In our designs
- Use its pinout and alternate-function tables to check which AF number puts USART2 or SPI1 on a pin before setting `GPIOx_AFRL/AFRH`.
- Absolute maximum ratings and I/O current limits come from here, not from the reference manual.

## Related
- [[Datasheet]]
- [[Pinout]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Which document tells you the alternate-function number for USART2_TX on PA2: the datasheet or the reference manual?
- Where do you find the maximum current one GPIO pin may source?

## My notes


## Sources
- ST, *STM32L412x8 STM32L412xB datasheet* (st.com product page, Documentation tab).
- ST RM0394, *STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual*.

