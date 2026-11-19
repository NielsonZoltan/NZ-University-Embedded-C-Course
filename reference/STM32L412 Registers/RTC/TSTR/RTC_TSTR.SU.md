---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 4c211931ad09
---
# RTC_TSTR.SU

**Second units in BCD format**

| | |
|---|---|
| Register | [[RTC_TSTR]] |
| Bits | `[3:0]` (4 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSTR_SU`, `RTC_TSTR_SU_Msk`, `RTC_TSTR_SU_Pos` |

## In C
```c
uint32_t v = (RTC->TSTR & RTC_TSTR_SU_Msk) >> RTC_TSTR_SU_Pos;  // read
RTC->TSTR = (RTC->TSTR & ~RTC_TSTR_SU_Msk) | (new_value << RTC_TSTR_SU_Pos);  // write
```

## Related
- [[RTC_TSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
