---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 0c1c44a37e8b
---
# RTC_ICSR.INIT

**Initialization mode**

| | |
|---|---|
| Register | [[RTC_ICSR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ICSR_INIT`, `RTC_ICSR_INIT_Msk`, `RTC_ICSR_INIT_Pos` |

## In C
```c
RTC->ICSR |= RTC_ICSR_INIT;    // set
RTC->ICSR &= ~RTC_ICSR_INIT;   // clear
if (RTC->ICSR & RTC_ICSR_INIT) { }  // test
```

## Related
- [[RTC_ICSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
