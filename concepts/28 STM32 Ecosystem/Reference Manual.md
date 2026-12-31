---
tags: [concept, stm32, group-documents]
status: seed
---
# Reference Manual

## The idea
ST's register-level description of every peripheral in a series (RM0394 for STM32L41x/42x).

## Why it matters
RM0394 is the main document for firmware on the STM32L412: every peripheral's function, every register and every bit, for the whole L41x to L46x family. Most course labs are reading RM0394 and turning it into register writes.

## In our designs
- The family covers more than the L412: check the datasheet that a peripheral or instance (e.g. a DAC) exists on your part before using its section.
- Read the functional description before the register tables; the order of steps often matters.

## Related
- [[Datasheet]]
- [[STM32L412 Register Map]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Why can a peripheral appear in RM0394 but not exist on the STM32L412?
- Which part of a reference manual chapter should you read before the register tables?

## My notes


## Sources
- ST RM0394, *STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual*.
- ST, *STM32L412x8 STM32L412xB datasheet* (st.com product page, Documentation tab).

