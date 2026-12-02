---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 7ef82c687e97
---
# RTC_TSSSR.SS

**Sub second value**

| | |
|---|---|
| Register | [[RTC_TSSSR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_TSSSR_SS`, `RTC_TSSSR_SS_Msk`, `RTC_TSSSR_SS_Pos` |

## In C
```c
uint32_t v = (RTC->TSSSR & RTC_TSSSR_SS_Msk) >> RTC_TSSSR_SS_Pos;  // read
RTC->TSSSR = (RTC->TSSSR & ~RTC_TSSSR_SS_Msk) | (new_value << RTC_TSSSR_SS_Pos);  // write
```

## Related
- [[RTC_TSSSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
