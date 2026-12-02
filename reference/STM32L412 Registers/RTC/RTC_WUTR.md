---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 2ef5109b4f06
---
# RTC_WUTR

**wakeup timer register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x014` |
| Address | RTC: `0x40002814` |
| Reset value | `0x0000FFFF` |
| Access | read-write |
| In C (CMSIS) | `RTC->WUTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[RTC_WUTR.WUTOCLR|WUTOCLR]] | read-write | Wakeup auto-reload output clear value |
| [15:0] | [[RTC_WUTR.WUT|WUT]] | read-write | Wakeup auto-reload value bits |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
