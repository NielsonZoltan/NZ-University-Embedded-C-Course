---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: a689308a838b
---
# RTC_MISR

**RTC masked interrupt status register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x054` |
| Address | RTC: `0x40002854` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RTC->MISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5] | [[RTC_MISR.ITSMF|ITSMF]] | read-only | Internal timestamp masked flag |
| [4] | [[RTC_MISR.TSOVMF|TSOVMF]] | read-only | Timestamp overflow masked flag |
| [3] | [[RTC_MISR.TSMF|TSMF]] | read-only | Timestamp masked flag |
| [2] | [[RTC_MISR.WUTMF|WUTMF]] | read-only | Wakeup timer masked flag |
| [1] | [[RTC_MISR.ALRBMF|ALRBMF]] | read-only | Alarm B masked flag |
| [0] | [[RTC_MISR.ALRAMF|ALRAMF]] | read-only | Alarm A masked flag |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
