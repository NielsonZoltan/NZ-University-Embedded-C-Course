---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 6a919793aad8
---
# RTC_SR

**RTC status register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x050` |
| Address | RTC: `0x40002850` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RTC->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5] | [[RTC_SR.ITSF|ITSF]] | read-only | Internal timestamp flag |
| [4] | [[RTC_SR.TSOVF|TSOVF]] | read-only | Timestamp overflow flag |
| [3] | [[RTC_SR.TSF|TSF]] | read-only | Timestamp flag |
| [2] | [[RTC_SR.WUTF|WUTF]] | read-only | Wakeup timer flag |
| [1] | [[RTC_SR.ALRBF|ALRBF]] | read-only | Alarm B flag |
| [0] | [[RTC_SR.ALRAF|ALRAF]] | read-only | Alarm A flag |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
