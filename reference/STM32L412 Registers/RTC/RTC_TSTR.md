---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: df265b1ce161
---
# RTC_TSTR

**time stamp time register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x030` |
| Address | RTC: `0x40002830` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RTC->TSTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22] | [[RTC_TSTR.PM|PM]] | read-only | AM/PM notation |
| [21:20] | [[RTC_TSTR.HT|HT]] | read-only | Hour tens in BCD format |
| [19:16] | [[RTC_TSTR.HU|HU]] | read-only | Hour units in BCD format |
| [14:12] | [[RTC_TSTR.MNT|MNT]] | read-only | Minute tens in BCD format |
| [11:8] | [[RTC_TSTR.MNU|MNU]] | read-only | Minute units in BCD format |
| [6:4] | [[RTC_TSTR.ST|ST]] | read-only | Second tens in BCD format |
| [3:0] | [[RTC_TSTR.SU|SU]] | read-only | Second units in BCD format |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
