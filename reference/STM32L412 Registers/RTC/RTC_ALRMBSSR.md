---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 68c9edd9356c
---
# RTC_ALRMBSSR

**alarm B sub second register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x04C` |
| Address | RTC: `0x4000284C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RTC->ALRMBSSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [27:24] | [[RTC_ALRMBSSR.MASKSS|MASKSS]] | read-write | Mask the most-significant bits starting at this bit |
| [14:0] | [[RTC_ALRMBSSR.SS|SS]] | read-write | Sub second value |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
