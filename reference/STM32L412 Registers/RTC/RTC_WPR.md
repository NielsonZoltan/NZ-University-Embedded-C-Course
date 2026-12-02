---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 37d1cbffe414
---
# RTC_WPR

**write protection register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x024` |
| Address | RTC: `0x40002824` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `RTC->WPR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[RTC_WPR.KEY|KEY]] | write-only | Write protection key |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
