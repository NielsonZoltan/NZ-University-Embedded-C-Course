---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 5fc17adb7986
---
# RTC_MISR.ITSMF

**Internal timestamp masked flag**

| | |
|---|---|
| Register | [[RTC_MISR]] |
| Bits | `[5]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_MISR_ITSMF`, `RTC_MISR_ITSMF_Msk`, `RTC_MISR_ITSMF_Pos` |

## In C
```c
RTC->MISR |= RTC_MISR_ITSMF;    // set
RTC->MISR &= ~RTC_MISR_ITSMF;   // clear
if (RTC->MISR & RTC_MISR_ITSMF) { }  // test
```

## Related
- [[RTC_MISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
