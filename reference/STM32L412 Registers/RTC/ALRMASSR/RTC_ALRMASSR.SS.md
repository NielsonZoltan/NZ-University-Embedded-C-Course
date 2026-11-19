---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 811f6d9415d6
---
# RTC_ALRMASSR.SS

**Sub seconds value**

| | |
|---|---|
| Register | [[RTC_ALRMASSR]] |
| Bits | `[14:0]` (15 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMASSR_SS`, `RTC_ALRMASSR_SS_Msk`, `RTC_ALRMASSR_SS_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMASSR & RTC_ALRMASSR_SS_Msk) >> RTC_ALRMASSR_SS_Pos;  // read
RTC->ALRMASSR = (RTC->ALRMASSR & ~RTC_ALRMASSR_SS_Msk) | (new_value << RTC_ALRMASSR_SS_Pos);  // write
```

## Related
- [[RTC_ALRMASSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
