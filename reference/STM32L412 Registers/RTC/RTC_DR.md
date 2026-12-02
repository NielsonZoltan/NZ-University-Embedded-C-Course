---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 78f8e9b3dbef
---
# RTC_DR

**date register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x004` |
| Address | RTC: `0x40002804` |
| Reset value | `0x00002101` |
| Access | read-write |
| In C (CMSIS) | `RTC->DR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23:20] | [[RTC_DR.YT|YT]] | read-write | Year tens in BCD format |
| [19:16] | [[RTC_DR.YU|YU]] | read-write | Year units in BCD format |
| [15:13] | [[RTC_DR.WDU|WDU]] | read-write | Week day units |
| [12] | [[RTC_DR.MT|MT]] | read-write | Month tens in BCD format |
| [11:8] | [[RTC_DR.MU|MU]] | read-write | Month units in BCD format |
| [5:4] | [[RTC_DR.DT|DT]] | read-write | Date tens in BCD format |
| [3:0] | [[RTC_DR.DU|DU]] | read-write | Date units in BCD format |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
