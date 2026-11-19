---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 6d2109c310d8
---
# RTC_TSDR

**time stamp date register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x034` |
| Address | RTC: `0x40002834` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RTC->TSDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:13] | [[RTC_TSDR.WDU|WDU]] | read-only | Week day units |
| [12] | [[RTC_TSDR.MT|MT]] | read-only | Month tens in BCD format |
| [11:8] | [[RTC_TSDR.MU|MU]] | read-only | Month units in BCD format |
| [5:4] | [[RTC_TSDR.DT|DT]] | read-only | Date tens in BCD format |
| [3:0] | [[RTC_TSDR.DU|DU]] | read-only | Date units in BCD format |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
