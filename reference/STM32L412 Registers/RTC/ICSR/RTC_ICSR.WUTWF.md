---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 821edc90d21f
---
# RTC_ICSR.WUTWF

**Wakeup timer write flag**

| | |
|---|---|
| Register | [[RTC_ICSR]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RTC_ICSR_WUTWF`, `RTC_ICSR_WUTWF_Msk`, `RTC_ICSR_WUTWF_Pos` |

## In C
```c
RTC->ICSR |= RTC_ICSR_WUTWF;    // set
RTC->ICSR &= ~RTC_ICSR_WUTWF;   // clear
if (RTC->ICSR & RTC_ICSR_WUTWF) { }  // test
```

## Related
- [[RTC_ICSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
