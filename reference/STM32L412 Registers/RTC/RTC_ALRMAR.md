---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 4054a6dae0fa
---
# RTC_ALRMAR

**RTC alarm A register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x040` |
| Address | RTC: `0x40002840` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RTC->ALRMAR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RTC_ALRMAR.MSK4|MSK4]] | read-write | Alarm B date mask |
| [30] | [[RTC_ALRMAR.WDSEL|WDSEL]] | read-write | Week day selection |
| [29:28] | [[RTC_ALRMAR.DT|DT]] | read-write | Date tens in BCD format |
| [27:24] | [[RTC_ALRMAR.DU|DU]] | read-write | Date units or day in BCD format |
| [23] | [[RTC_ALRMAR.MSK3|MSK3]] | read-write | Alarm B hours mask |
| [22] | [[RTC_ALRMAR.PM|PM]] | read-write | AM/PM notation |
| [21:20] | [[RTC_ALRMAR.HT|HT]] | read-write | Hour tens in BCD format |
| [19:16] | [[RTC_ALRMAR.HU|HU]] | read-write | Hour units in BCD format |
| [15] | [[RTC_ALRMAR.MSK2|MSK2]] | read-write | Alarm B minutes mask |
| [14:12] | [[RTC_ALRMAR.MNT|MNT]] | read-write | Minute tens in BCD format |
| [11:8] | [[RTC_ALRMAR.MNU|MNU]] | read-write | Minute units in BCD format |
| [7] | [[RTC_ALRMAR.MSK1|MSK1]] | read-write | Alarm B seconds mask |
| [6:4] | [[RTC_ALRMAR.ST|ST]] | read-write | Second tens in BCD format |
| [3:0] | [[RTC_ALRMAR.SU|SU]] | read-write | Second units in BCD format |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
