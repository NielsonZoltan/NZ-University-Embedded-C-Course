---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: d19ee8d48a64
---
# RTC_TR.PM

**AM/PM notation**

| | |
|---|---|
| Register | [[RTC_TR]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TR_PM`, `RTC_TR_PM_Msk`, `RTC_TR_PM_Pos` |

## In C
```c
RTC->TR |= RTC_TR_PM;    // set
RTC->TR &= ~RTC_TR_PM;   // clear
if (RTC->TR & RTC_TR_PM) { }  // test
```

## Related
- [[RTC_TR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
