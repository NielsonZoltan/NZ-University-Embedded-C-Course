---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: e76a18322456
---
# RTC_TSTR.MNT

**Minute tens in BCD format**

| | |
|---|---|
| Register | [[RTC_TSTR]] |
| Bits | `[14:12]` (3 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSTR_MNT`, `RTC_TSTR_MNT_Msk`, `RTC_TSTR_MNT_Pos` |

## In C
```c
uint32_t v = (RTC->TSTR & RTC_TSTR_MNT_Msk) >> RTC_TSTR_MNT_Pos;  // read
RTC->TSTR = (RTC->TSTR & ~RTC_TSTR_MNT_Msk) | (new_value << RTC_TSTR_MNT_Pos);  // write
```

## Related
- [[RTC_TSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
