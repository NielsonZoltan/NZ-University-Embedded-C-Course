---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 711a04a65ddb
---
# RTC_SHIFTR

**shift control register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x02C` |
| Address | RTC: `0x4000282C` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `RTC->SHIFTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RTC_SHIFTR.ADD1S|ADD1S]] | write-only | Add one second |
| [14:0] | [[RTC_SHIFTR.SUBFS|SUBFS]] | write-only | Subtract a fraction of a second |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
