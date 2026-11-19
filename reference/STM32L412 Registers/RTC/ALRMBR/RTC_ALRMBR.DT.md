---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: f438fe4a1751
---
# RTC_ALRMBR.DT

**Date tens in BCD format**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[29:28]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_DT`, `RTC_ALRMBR_DT_Msk`, `RTC_ALRMBR_DT_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMBR & RTC_ALRMBR_DT_Msk) >> RTC_ALRMBR_DT_Pos;  // read
RTC->ALRMBR = (RTC->ALRMBR & ~RTC_ALRMBR_DT_Msk) | (new_value << RTC_ALRMBR_DT_Pos);  // write
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
