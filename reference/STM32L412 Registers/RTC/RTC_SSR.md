---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: fe829038d640
---
# RTC_SSR

**RTC sub second register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x008` |
| Address | RTC: `0x40002808` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RTC->SSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[RTC_SSR.SS|SS]] | read-only | Sub second value |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
