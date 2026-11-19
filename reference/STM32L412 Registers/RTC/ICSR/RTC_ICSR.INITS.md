---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 573b93514cd2
---
# RTC_ICSR.INITS

**Initialization status flag**

| | |
|---|---|
| Register | [[RTC_ICSR]] |
| Bits | `[4]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ICSR_INITS`, `RTC_ICSR_INITS_Msk`, `RTC_ICSR_INITS_Pos` |

## In C
```c
RTC->ICSR |= RTC_ICSR_INITS;    // set
RTC->ICSR &= ~RTC_ICSR_INITS;   // clear
if (RTC->ICSR & RTC_ICSR_INITS) { }  // test
```

## Related
- [[RTC_ICSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
