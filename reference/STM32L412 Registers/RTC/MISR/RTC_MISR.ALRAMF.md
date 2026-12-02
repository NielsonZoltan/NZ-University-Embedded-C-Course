---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 2f584cbb2e51
---
# RTC_MISR.ALRAMF

**Alarm A masked flag**

| | |
|---|---|
| Register | [[RTC_MISR]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_MISR_ALRAMF`, `RTC_MISR_ALRAMF_Msk`, `RTC_MISR_ALRAMF_Pos` |

## In C
```c
RTC->MISR |= RTC_MISR_ALRAMF;    // set
RTC->MISR &= ~RTC_MISR_ALRAMF;   // clear
if (RTC->MISR & RTC_MISR_ALRAMF) { }  // test
```

## Related
- [[RTC_MISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
