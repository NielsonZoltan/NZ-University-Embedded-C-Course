---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a42508592281
---
# RTC_TSTR.PM

**AM/PM notation**

| | |
|---|---|
| Register | [[RTC_TSTR]] |
| Bits | `[22]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSTR_PM`, `RTC_TSTR_PM_Msk`, `RTC_TSTR_PM_Pos` |

## In C
```c
RTC->TSTR |= RTC_TSTR_PM;    // set
RTC->TSTR &= ~RTC_TSTR_PM;   // clear
if (RTC->TSTR & RTC_TSTR_PM) { }  // test
```

## Related
- [[RTC_TSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
