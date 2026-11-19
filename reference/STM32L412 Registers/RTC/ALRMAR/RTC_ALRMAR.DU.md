---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 1d2d94218c82
---
# RTC_ALRMAR.DU

**Date units or day in BCD format**

| | |
|---|---|
| Register | [[RTC_ALRMAR]] |
| Bits | `[27:24]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMAR_DU`, `RTC_ALRMAR_DU_Msk`, `RTC_ALRMAR_DU_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMAR & RTC_ALRMAR_DU_Msk) >> RTC_ALRMAR_DU_Pos;  // read
RTC->ALRMAR = (RTC->ALRMAR & ~RTC_ALRMAR_DU_Msk) | (new_value << RTC_ALRMAR_DU_Pos);  // write
```

## Related
- [[RTC_ALRMAR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
