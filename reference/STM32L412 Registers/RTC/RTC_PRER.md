---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: cbb70380e236
---
# RTC_PRER

**prescaler register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x010` |
| Address | RTC: `0x40002810` |
| Reset value | `0x007F00FF` |
| Access | read-write |
| In C (CMSIS) | `RTC->PRER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22:16] | [[RTC_PRER.PREDIV_A|PREDIV_A]] | read-write | Asynchronous prescaler factor |
| [14:0] | [[RTC_PRER.PREDIV_S|PREDIV_S]] | read-write | Synchronous prescaler factor |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
