---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 90aad551b565
---
# RTC_SCR

**RTC status clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x05C` |
| Address | RTC: `0x4000285C` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `RTC->SCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5] | [[RTC_SCR.CITSF|CITSF]] | write-only | Clear internal timestamp flag |
| [4] | [[RTC_SCR.CTSOVF|CTSOVF]] | write-only | Clear timestamp overflow flag |
| [3] | [[RTC_SCR.CTSF|CTSF]] | write-only | Clear timestamp flag |
| [2] | [[RTC_SCR.CWUTF|CWUTF]] | write-only | Clear wakeup timer flag |
| [1] | [[RTC_SCR.CALRBF|CALRBF]] | write-only | Clear alarm B flag |
| [0] | [[RTC_SCR.CALRAF|CALRAF]] | write-only | Clear alarm A flag |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
