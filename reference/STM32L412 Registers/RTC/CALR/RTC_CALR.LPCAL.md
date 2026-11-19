---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a1818c12d753
---
# RTC_CALR.LPCAL

**Calibration low-power mode**

| | |
|---|---|
| Register | [[RTC_CALR]] |
| Bits | `[21]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CALR_LPCAL`, `RTC_CALR_LPCAL_Msk`, `RTC_CALR_LPCAL_Pos` |

## In C
```c
RTC->CALR |= RTC_CALR_LPCAL;    // set
RTC->CALR &= ~RTC_CALR_LPCAL;   // clear
if (RTC->CALR & RTC_CALR_LPCAL) { }  // test
```

## Related
- [[RTC_CALR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
