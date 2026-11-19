---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 71204b8ab2f4
---
# RTC_CALR.CALM

**Calibration minus**

| | |
|---|---|
| Register | [[RTC_CALR]] |
| Bits | `[8:0]` (9 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CALR_CALM`, `RTC_CALR_CALM_Msk`, `RTC_CALR_CALM_Pos` |

## In C
```c
uint32_t v = (RTC->CALR & RTC_CALR_CALM_Msk) >> RTC_CALR_CALM_Pos;  // read
RTC->CALR = (RTC->CALR & ~RTC_CALR_CALM_Msk) | (new_value << RTC_CALR_CALM_Pos);  // write
```

## Related
- [[RTC_CALR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
