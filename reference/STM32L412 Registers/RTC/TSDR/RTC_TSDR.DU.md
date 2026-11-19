---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 36f6fb557bdd
---
# RTC_TSDR.DU

**Date units in BCD format**

| | |
|---|---|
| Register | [[RTC_TSDR]] |
| Bits | `[3:0]` (4 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSDR_DU`, `RTC_TSDR_DU_Msk`, `RTC_TSDR_DU_Pos` |

## In C
```c
uint32_t v = (RTC->TSDR & RTC_TSDR_DU_Msk) >> RTC_TSDR_DU_Pos;  // read
RTC->TSDR = (RTC->TSDR & ~RTC_TSDR_DU_Msk) | (new_value << RTC_TSDR_DU_Pos);  // write
```

## Related
- [[RTC_TSDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
