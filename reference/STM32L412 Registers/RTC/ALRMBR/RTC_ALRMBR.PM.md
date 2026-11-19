---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 54700b2a56bf
---
# RTC_ALRMBR.PM

**AM/PM notation**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_PM`, `RTC_ALRMBR_PM_Msk`, `RTC_ALRMBR_PM_Pos` |

## In C
```c
RTC->ALRMBR |= RTC_ALRMBR_PM;    // set
RTC->ALRMBR &= ~RTC_ALRMBR_PM;   // clear
if (RTC->ALRMBR & RTC_ALRMBR_PM) { }  // test
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
