---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: c43dbd67f8a9
---
# RTC_SSR.SS

**Sub second value**

| | |
|---|---|
| Register | [[RTC_SSR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SSR_SS`, `RTC_SSR_SS_Msk`, `RTC_SSR_SS_Pos` |

## In C
```c
uint32_t v = (RTC->SSR & RTC_SSR_SS_Msk) >> RTC_SSR_SS_Pos;  // read
RTC->SSR = (RTC->SSR & ~RTC_SSR_SS_Msk) | (new_value << RTC_SSR_SS_Pos);  // write
```

## Related
- [[RTC_SSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
