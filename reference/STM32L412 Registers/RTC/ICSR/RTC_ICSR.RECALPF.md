---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: c3a2dd5ff0c8
---
# RTC_ICSR.RECALPF

**Recalibration pending Flag**

| | |
|---|---|
| Register | [[RTC_ICSR]] |
| Bits | `[16]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ICSR_RECALPF`, `RTC_ICSR_RECALPF_Msk`, `RTC_ICSR_RECALPF_Pos` |

## In C
```c
RTC->ICSR |= RTC_ICSR_RECALPF;    // set
RTC->ICSR &= ~RTC_ICSR_RECALPF;   // clear
if (RTC->ICSR & RTC_ICSR_RECALPF) { }  // test
```

## Related
- [[RTC_ICSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
