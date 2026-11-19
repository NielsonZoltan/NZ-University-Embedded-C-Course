---
tags: [reference, register, stm32l412, rtc]
status: stub
gen: 9a4b415a4f80
---
# RTC_CALR

**RTC calibration register**

| | |
|---|---|
| Peripheral | [[STM32L412 RTC|RTC]] |
| Offset | `0x028` |
| Address | RTC: `0x40002828` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RTC->CALR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [21] | [[RTC_CALR.LPCAL|LPCAL]] | read-write | Calibration low-power mode |
| [15] | [[RTC_CALR.CALP|CALP]] | read-write | Increase frequency of RTC by 488.5 ppm |
| [14] | [[RTC_CALR.CALW8|CALW8]] | read-write | Use an 8-second calibration cycle period |
| [13] | [[RTC_CALR.CALW16|CALW16]] | read-write | Use a 16-second calibration cycle period |
| [8:0] | [[RTC_CALR.CALM|CALM]] | read-write | Calibration minus |

## Related
- [[STM32L412 RTC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
