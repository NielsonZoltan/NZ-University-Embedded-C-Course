---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 588f95046949
---
# RTC_ALRMBR.MSK1

**Alarm B seconds mask**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_MSK1`, `RTC_ALRMBR_MSK1_Msk`, `RTC_ALRMBR_MSK1_Pos` |

## In C
```c
RTC->ALRMBR |= RTC_ALRMBR_MSK1;    // set
RTC->ALRMBR &= ~RTC_ALRMBR_MSK1;   // clear
if (RTC->ALRMBR & RTC_ALRMBR_MSK1) { }  // test
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
