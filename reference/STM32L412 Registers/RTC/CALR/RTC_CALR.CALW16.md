---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: b76188d3d7fd
---
# RTC_CALR.CALW16

**Use a 16-second calibration cycle period**

| | |
|---|---|
| Register | [[RTC_CALR]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CALR_CALW16`, `RTC_CALR_CALW16_Msk`, `RTC_CALR_CALW16_Pos` |

## In C
```c
RTC->CALR |= RTC_CALR_CALW16;    // set
RTC->CALR &= ~RTC_CALR_CALW16;   // clear
if (RTC->CALR & RTC_CALR_CALW16) { }  // test
```

## Related
- [[RTC_CALR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
