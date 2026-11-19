---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 8f3702fbfb87
---
# RTC_CALR.CALP

**Increase frequency of RTC by 488.5 ppm**

| | |
|---|---|
| Register | [[RTC_CALR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CALR_CALP`, `RTC_CALR_CALP_Msk`, `RTC_CALR_CALP_Pos` |

## In C
```c
RTC->CALR |= RTC_CALR_CALP;    // set
RTC->CALR &= ~RTC_CALR_CALP;   // clear
if (RTC->CALR & RTC_CALR_CALP) { }  // test
```

## Related
- [[RTC_CALR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
