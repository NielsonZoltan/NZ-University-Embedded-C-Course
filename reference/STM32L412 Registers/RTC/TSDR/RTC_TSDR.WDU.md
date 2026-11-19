---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 3eb07dd3c3fa
---
# RTC_TSDR.WDU

**Week day units**

| | |
|---|---|
| Register | [[RTC_TSDR]] |
| Bits | `[15:13]` (3 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSDR_WDU`, `RTC_TSDR_WDU_Msk`, `RTC_TSDR_WDU_Pos` |

## In C
```c
uint32_t v = (RTC->TSDR & RTC_TSDR_WDU_Msk) >> RTC_TSDR_WDU_Pos;  // read
RTC->TSDR = (RTC->TSDR & ~RTC_TSDR_WDU_Msk) | (new_value << RTC_TSDR_WDU_Pos);  // write
```

## Related
- [[RTC_TSDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
