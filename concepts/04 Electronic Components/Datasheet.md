---
tags: [concept, components, group-choosing-parts]
status: seed
---
# Datasheet

## The idea
The manufacturer's document for a part: ratings, characteristics, pinout, timing.

A typical datasheet has: features summary, pinout and pin descriptions, **Absolute Maximum
Ratings** (never exceed, not even briefly), **recommended operating conditions**, electrical
characteristics tables (min / typ / max), timing diagrams, application circuit, package drawing.

Reading habits:
- Design to **min/max**, not "typ". Typical is one good part at room temperature.
- Read the conditions on every table row (temperature, supply, load).
- Read the footnotes; that's where the catches live.
- Check the errata sheet as well.

## Why it matters
For an MCU, ST splits the information up:
- **Datasheet** (one per device line, e.g. STM32L412xx): pinout, alternate functions, electrical
  limits, package. "What is this chip, and what can I connect to it?"
- **Reference manual** (RM0394 for the whole STM32L41x-L46x family): every peripheral and register.
  "How do I program it?" See [[Reference Manual]].
- **Programming manual** (PM0214 for Cortex-M4): the core's instructions and core peripherals.
- **Errata sheet**: known silicon bugs and workarounds.
- **Board user manual** (UM1956 for NUCLEO-32): the board's wiring.

## In our designs
- "Which pin can be USART2 TX?" is the datasheet's alternate function table, not the reference
  manual.
- Every datasheet we use is stored in the team's datasheet library (NZ-Engineering/Datasheets on
  SharePoint), named and indexed, so everyone reads the same revision.

## Related
- [[Reference Manual]]
- [[Absolute Maximum Ratings]]
- [[Electronic Components - Index]]

## Check yourself
- What's the difference between an absolute maximum rating and a recommended operating condition?
- Which ST document would you open to find the alternate functions of PA2? To find the bits of USART_CR1?
- Why design to the min/max columns, not typ?

## My notes


## Sources
- ST document split (datasheet / reference manual / programming manual / errata): st.com document pages for STM32L412; RM0394, PM0214, UM1956.
- Reading practice: general practice, not checked against a source.
