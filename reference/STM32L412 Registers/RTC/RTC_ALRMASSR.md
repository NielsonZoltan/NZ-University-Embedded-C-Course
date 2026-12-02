---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 6d834b7ceb39
---
# RTC_ALRMASSR

**alarm A sub second register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x044` |
| Address | RTC: `0x40002844` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RTC->ALRMASSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [27:24] | [[RTC_ALRMASSR.MASKSS|MASKSS]] | read-write | Mask the most-significant bits starting at this bit |
| [14:0] | [[RTC_ALRMASSR.SS|SS]] | read-write | Sub seconds value |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
