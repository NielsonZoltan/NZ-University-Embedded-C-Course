---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 2f4841a9d626
---
# RTC_MISR.TSOVMF

**Timestamp overflow masked flag**

| | |
|---|---|
| Register | [[RTC_MISR]] |
| Bits | `[4]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_MISR_TSOVMF`, `RTC_MISR_TSOVMF_Msk`, `RTC_MISR_TSOVMF_Pos` |

## In C
```c
RTC->MISR |= RTC_MISR_TSOVMF;    // set
RTC->MISR &= ~RTC_MISR_TSOVMF;   // clear
if (RTC->MISR & RTC_MISR_TSOVMF) { }  // test
```

## Related
- [[RTC_MISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
