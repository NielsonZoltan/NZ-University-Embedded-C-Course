---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: bda83a750fa6
---
# RTC_ALRMBR.MSK2

**Alarm B minutes mask**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_MSK2`, `RTC_ALRMBR_MSK2_Msk`, `RTC_ALRMBR_MSK2_Pos` |

## In C
```c
RTC->ALRMBR |= RTC_ALRMBR_MSK2;    // set
RTC->ALRMBR &= ~RTC_ALRMBR_MSK2;   // clear
if (RTC->ALRMBR & RTC_ALRMBR_MSK2) { }  // test
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
