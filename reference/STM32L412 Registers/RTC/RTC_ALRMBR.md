---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: d1c04a292f2d
---
# RTC_ALRMBR

**RTC alarm B register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x048` |
| Address | RTC: `0x40002848` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RTC->ALRMBR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RTC_ALRMBR.MSK4|MSK4]] | read-write | Alarm B date mask |
| [30] | [[RTC_ALRMBR.WDSEL|WDSEL]] | read-write | Week day selection |
| [29:28] | [[RTC_ALRMBR.DT|DT]] | read-write | Date tens in BCD format |
| [27:24] | [[RTC_ALRMBR.DU|DU]] | read-write | Date units or day in BCD format |
| [23] | [[RTC_ALRMBR.MSK3|MSK3]] | read-write | Alarm B hours mask |
| [22] | [[RTC_ALRMBR.PM|PM]] | read-write | AM/PM notation |
| [21:20] | [[RTC_ALRMBR.HT|HT]] | read-write | Hour tens in BCD format |
| [19:16] | [[RTC_ALRMBR.HU|HU]] | read-write | Hour units in BCD format |
| [15] | [[RTC_ALRMBR.MSK2|MSK2]] | read-write | Alarm B minutes mask |
| [14:12] | [[RTC_ALRMBR.MNT|MNT]] | read-write | Minute tens in BCD format |
| [11:8] | [[RTC_ALRMBR.MNU|MNU]] | read-write | Minute units in BCD format |
| [7] | [[RTC_ALRMBR.MSK1|MSK1]] | read-write | Alarm B seconds mask |
| [6:4] | [[RTC_ALRMBR.ST|ST]] | read-write | Second tens in BCD format |
| [3:0] | [[RTC_ALRMBR.SU|SU]] | read-write | Second units in BCD format |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
