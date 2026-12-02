---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: c028abc86523
---
# RTC_ALRMBR.MNT

**Minute tens in BCD format**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[14:12]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_MNT`, `RTC_ALRMBR_MNT_Msk`, `RTC_ALRMBR_MNT_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMBR & RTC_ALRMBR_MNT_Msk) >> RTC_ALRMBR_MNT_Pos;  // read
RTC->ALRMBR = (RTC->ALRMBR & ~RTC_ALRMBR_MNT_Msk) | (new_value << RTC_ALRMBR_MNT_Pos);  // write
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
