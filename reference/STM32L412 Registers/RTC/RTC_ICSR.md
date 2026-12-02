---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 0ea5f4085b30
---
# RTC_ICSR

**RTC initialization control and status register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x00C` |
| Address | RTC: `0x4000280C` |
| Reset value | `0x00000007` |
| In C (CMSIS) | `RTC->ICSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[RTC_ICSR.RECALPF|RECALPF]] | read-only | Recalibration pending Flag |
| [7] | [[RTC_ICSR.INIT|INIT]] | read-write | Initialization mode |
| [6] | [[RTC_ICSR.INITF|INITF]] | read-only | Initialization flag |
| [5] | [[RTC_ICSR.RSF|RSF]] | read-write | Registers synchronization flag |
| [4] | [[RTC_ICSR.INITS|INITS]] | read-only | Initialization status flag |
| [3] | [[RTC_ICSR.SHPF|SHPF]] | read-write | Shift operation pending |
| [2] | [[RTC_ICSR.WUTWF|WUTWF]] | read-only | Wakeup timer write flag |
| [1] | [[RTC_ICSR.ALRBWF|ALRBWF]] | read-only | Alarm B write flag |
| [0] | [[RTC_ICSR.ALRAWF|ALRAWF]] | read-only | Alarm A write flag |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
