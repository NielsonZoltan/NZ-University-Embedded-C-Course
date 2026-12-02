---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a2968919903b
---
# RTC_TSTR.HU

**Hour units in BCD format**

| | |
|---|---|
| Register | [[RTC_TSTR]] |
| Bits | `[19:16]` (4 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSTR_HU`, `RTC_TSTR_HU_Msk`, `RTC_TSTR_HU_Pos` |

## In C
```c
uint32_t v = (RTC->TSTR & RTC_TSTR_HU_Msk) >> RTC_TSTR_HU_Pos;  // read
RTC->TSTR = (RTC->TSTR & ~RTC_TSTR_HU_Msk) | (new_value << RTC_TSTR_HU_Pos);  // write
```

## Related
- [[RTC_TSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
