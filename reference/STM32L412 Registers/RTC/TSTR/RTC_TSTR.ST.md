---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: d8227a54d747
---
# RTC_TSTR.ST

**Second tens in BCD format**

| | |
|---|---|
| Register | [[RTC_TSTR]] |
| Bits | `[6:4]` (3 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSTR_ST`, `RTC_TSTR_ST_Msk`, `RTC_TSTR_ST_Pos` |

## In C
```c
uint32_t v = (RTC->TSTR & RTC_TSTR_ST_Msk) >> RTC_TSTR_ST_Pos;  // read
RTC->TSTR = (RTC->TSTR & ~RTC_TSTR_ST_Msk) | (new_value << RTC_TSTR_ST_Pos);  // write
```

## Related
- [[RTC_TSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
