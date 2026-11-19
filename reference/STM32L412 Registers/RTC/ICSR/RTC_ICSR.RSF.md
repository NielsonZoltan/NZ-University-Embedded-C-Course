---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 7f8260df152e
---
# RTC_ICSR.RSF

**Registers synchronization flag**

| | |
|---|---|
| Register | [[RTC_ICSR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ICSR_RSF`, `RTC_ICSR_RSF_Msk`, `RTC_ICSR_RSF_Pos` |

## In C
```c
RTC->ICSR |= RTC_ICSR_RSF;    // set
RTC->ICSR &= ~RTC_ICSR_RSF;   // clear
if (RTC->ICSR & RTC_ICSR_RSF) { }  // test
```

## Related
- [[RTC_ICSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
