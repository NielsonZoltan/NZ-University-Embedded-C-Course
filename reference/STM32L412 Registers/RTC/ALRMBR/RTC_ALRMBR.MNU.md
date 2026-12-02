---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 7e871e71fc60
---
# RTC_ALRMBR.MNU

**Minute units in BCD format**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[11:8]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_MNU`, `RTC_ALRMBR_MNU_Msk`, `RTC_ALRMBR_MNU_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMBR & RTC_ALRMBR_MNU_Msk) >> RTC_ALRMBR_MNU_Pos;  // read
RTC->ALRMBR = (RTC->ALRMBR & ~RTC_ALRMBR_MNU_Msk) | (new_value << RTC_ALRMBR_MNU_Pos);  // write
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
