---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 0fafb7e96c84
---
# RTC_TR.HT

**Hour tens in BCD format**

| | |
|---|---|
| Register | [[RTC_TR]] |
| Bits | `[21:20]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TR_HT`, `RTC_TR_HT_Msk`, `RTC_TR_HT_Pos` |

## In C
```c
uint32_t v = (RTC->TR & RTC_TR_HT_Msk) >> RTC_TR_HT_Pos;  // read
RTC->TR = (RTC->TR & ~RTC_TR_HT_Msk) | (new_value << RTC_TR_HT_Pos);  // write
```

## Related
- [[RTC_TR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
