---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a85fdbae6ffb
---
# RTC_ICSR.INITF

**Initialization flag**

| | |
|---|---|
| Register | [[RTC_ICSR]] |
| Bits | `[6]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ICSR_INITF`, `RTC_ICSR_INITF_Msk`, `RTC_ICSR_INITF_Pos` |

## In C
```c
RTC->ICSR |= RTC_ICSR_INITF;    // set
RTC->ICSR &= ~RTC_ICSR_INITF;   // clear
if (RTC->ICSR & RTC_ICSR_INITF) { }  // test
```

## Related
- [[RTC_ICSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
