---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a021ddc62a52
---
# RTC_ALRMBR.DU

**Date units or day in BCD format**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[27:24]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_DU`, `RTC_ALRMBR_DU_Msk`, `RTC_ALRMBR_DU_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMBR & RTC_ALRMBR_DU_Msk) >> RTC_ALRMBR_DU_Pos;  // read
RTC->ALRMBR = (RTC->ALRMBR & ~RTC_ALRMBR_DU_Msk) | (new_value << RTC_ALRMBR_DU_Pos);  // write
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
