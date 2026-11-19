---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: d57d71e37999
---
# RTC_TR

**time register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x000` |
| Address | RTC: `0x40002800` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RTC->TR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22] | [[RTC_TR.PM|PM]] | read-write | AM/PM notation |
| [21:20] | [[RTC_TR.HT|HT]] | read-write | Hour tens in BCD format |
| [19:16] | [[RTC_TR.HU|HU]] | read-write | Hour units in BCD format |
| [14:12] | [[RTC_TR.MNT|MNT]] | read-write | Minute tens in BCD format |
| [11:8] | [[RTC_TR.MNU|MNU]] | read-write | Minute units in BCD format |
| [6:4] | [[RTC_TR.ST|ST]] | read-write | Second tens in BCD format |
| [3:0] | [[RTC_TR.SU|SU]] | read-write | Second units in BCD format |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
