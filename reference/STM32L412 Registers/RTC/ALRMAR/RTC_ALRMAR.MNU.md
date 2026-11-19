---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 5a1173ffd623
---
# RTC_ALRMAR.MNU

**Minute units in BCD format**

| | |
|---|---|
| Register | [[RTC_ALRMAR]] |
| Bits | `[11:8]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMAR_MNU`, `RTC_ALRMAR_MNU_Msk`, `RTC_ALRMAR_MNU_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMAR & RTC_ALRMAR_MNU_Msk) >> RTC_ALRMAR_MNU_Pos;  // read
RTC->ALRMAR = (RTC->ALRMAR & ~RTC_ALRMAR_MNU_Msk) | (new_value << RTC_ALRMAR_MNU_Pos);  // write
```

## Related
- [[RTC_ALRMAR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
