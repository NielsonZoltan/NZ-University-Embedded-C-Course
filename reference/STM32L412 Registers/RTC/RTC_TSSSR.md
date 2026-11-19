---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: ec48ecd1e17b
---
# RTC_TSSSR

**timestamp sub second register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x038` |
| Address | RTC: `0x40002838` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RTC->TSSSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[RTC_TSSSR.SS|SS]] | read-only | Sub second value |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
