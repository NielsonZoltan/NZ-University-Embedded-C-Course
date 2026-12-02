---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 1e9313d49f60
---
# RTC_ALRMASSR.MASKSS

**Mask the most-significant bits starting at this bit**

| | |
|---|---|
| Register | [[RTC_ALRMASSR]] |
| Bits | `[27:24]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMASSR_MASKSS`, `RTC_ALRMASSR_MASKSS_Msk`, `RTC_ALRMASSR_MASKSS_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMASSR & RTC_ALRMASSR_MASKSS_Msk) >> RTC_ALRMASSR_MASKSS_Pos;  // read
RTC->ALRMASSR = (RTC->ALRMASSR & ~RTC_ALRMASSR_MASKSS_Msk) | (new_value << RTC_ALRMASSR_MASKSS_Pos);  // write
```

## Related
- [[RTC_ALRMASSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
