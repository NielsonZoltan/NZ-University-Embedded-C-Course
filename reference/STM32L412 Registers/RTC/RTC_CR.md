---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 3a9a9d54adab
---
# RTC_CR

**RTC control register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x018` |
| Address | RTC: `0x40002818` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `RTC->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RTC_CR.OUT2EN|OUT2EN]] | read-write | RTC_OUT2 output enable |
| [30] | [[RTC_CR.TAMPALRM_TYPE|TAMPALRM_TYPE]] | read-write | TAMPALRM output type |
| [29] | [[RTC_CR.TAMPALRM_PU|TAMPALRM_PU]] | read-write | TAMPALRM pull-up enable |
| [26] | [[RTC_CR.TAMPOE|TAMPOE]] | read-write | Tamper detection output enable on TAMPALRM |
| [25] | [[RTC_CR.TAMPTS|TAMPTS]] | read-write | Activate timestamp on tamper detection event |
| [24] | [[RTC_CR.ITSE|ITSE]] | read-write | timestamp on internal event enable |
| [23] | [[RTC_CR.COE|COE]] | read-write | Calibration output enable |
| [22:21] | [[RTC_CR.OSEL|OSEL]] | read-write | Output selection |
| [20] | [[RTC_CR.POL|POL]] | read-write | Output polarity |
| [19] | [[RTC_CR.COSEL|COSEL]] | read-write | Calibration output selection |
| [18] | [[RTC_CR.BKP|BKP]] | read-write | Backup |
| [17] | [[RTC_CR.SUB1H|SUB1H]] | write-only | Subtract 1 hour (winter time change) |
| [16] | [[RTC_CR.ADD1H|ADD1H]] | write-only | Add 1 hour (summer time change) |
| [15] | [[RTC_CR.TSIE|TSIE]] | read-write | Timestamp interrupt enable |
| [14] | [[RTC_CR.WUTIE|WUTIE]] | read-write | Wakeup timer interrupt enable |
| [13] | [[RTC_CR.ALRBIE|ALRBIE]] | read-write | Alarm B interrupt enable |
| [12] | [[RTC_CR.ALRAIE|ALRAIE]] | read-write | Alarm A interrupt enable |
| [11] | [[RTC_CR.TSE|TSE]] | read-write | timestamp enable |
| [10] | [[RTC_CR.WUTE|WUTE]] | read-write | Wakeup timer enable |
| [9] | [[RTC_CR.ALRBE|ALRBE]] | read-write | Alarm B enable |
| [8] | [[RTC_CR.ALRAE|ALRAE]] | read-write | Alarm A enable |
| [6] | [[RTC_CR.FMT|FMT]] | read-write | Hour format |
| [5] | [[RTC_CR.BYPSHAD|BYPSHAD]] | read-write | Bypass the shadow registers |
| [4] | [[RTC_CR.REFCKON|REFCKON]] | read-write | RTC_REFIN reference clock detection enable (50 or 60 Hz) |
| [3] | [[RTC_CR.TSEDGE|TSEDGE]] | read-write | Timestamp event active edge |
| [2:0] | [[RTC_CR.WUCKSEL|WUCKSEL]] | read-write | ck_wut wakeup clock selection |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
