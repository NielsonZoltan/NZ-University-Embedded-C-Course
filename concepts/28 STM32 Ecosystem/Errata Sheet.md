---
tags: [concept, stm32, group-documents]
status: seed
---
# Errata Sheet

## The idea
ST's list of known silicon bugs and workarounds. Check it when something "can't" happen.

## Why it matters
Silicon has bugs. The errata sheet lists the known ones for each chip revision with workarounds. When hardware does something the reference manual says it can't, check the errata before doubting your code for another day.

## In our designs
- Find the chip revision in `DBGMCU->IDCODE` (REV_ID) and read only the entries that apply to it.
- Check the errata for each peripheral you use at design time, not only when debugging.

## Related
- [[Reference Manual]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- How do you find which silicon revision your STM32 is?
- A peripheral flag sets when the manual says it can't. What document do you check?

## My notes


## Sources
- ST, STM32L41xxx/42xxx errata sheet (st.com product page, Documentation tab).

