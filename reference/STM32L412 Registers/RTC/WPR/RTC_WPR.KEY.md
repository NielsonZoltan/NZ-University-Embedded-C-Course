---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: d989532e928c
---
# RTC_WPR.KEY

**Write protection key**

| | |
|---|---|
| Register | [[RTC_WPR]] |
| Bits | `[7:0]` (8 bits) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_WPR_KEY`, `RTC_WPR_KEY_Msk`, `RTC_WPR_KEY_Pos` |

## In C
```c
uint32_t v = (RTC->WPR & RTC_WPR_KEY_Msk) >> RTC_WPR_KEY_Pos;  // read
RTC->WPR = (RTC->WPR & ~RTC_WPR_KEY_Msk) | (new_value << RTC_WPR_KEY_Pos);  // write
```

## Related
- [[RTC_WPR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
