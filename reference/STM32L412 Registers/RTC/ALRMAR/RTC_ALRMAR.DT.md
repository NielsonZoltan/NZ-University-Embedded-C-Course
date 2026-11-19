---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: cdd3860dec21
---
# RTC_ALRMAR.DT

**Date tens in BCD format**

| | |
|---|---|
| Register | [[RTC_ALRMAR]] |
| Bits | `[29:28]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMAR_DT`, `RTC_ALRMAR_DT_Msk`, `RTC_ALRMAR_DT_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMAR & RTC_ALRMAR_DT_Msk) >> RTC_ALRMAR_DT_Pos;  // read
RTC->ALRMAR = (RTC->ALRMAR & ~RTC_ALRMAR_DT_Msk) | (new_value << RTC_ALRMAR_DT_Pos);  // write
```

## Related
- [[RTC_ALRMAR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
