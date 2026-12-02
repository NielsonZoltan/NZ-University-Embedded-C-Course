---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 352888a94c60
---
# LL_RTC_ALMB_GetSubSecondMask

**Get Alarm B Mask the most-significant bits starting at this bit**

```c
uint32_t LL_RTC_ALMB_GetSubSecondMask(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
If binary mode is none, Value between Min_Data=0x0 and Max_Data=0xF else Value between Min_Data=0x0 and Max_Data=0x3F

## Registers it touches
- `RTC_ALRMBSSR` `MASKSS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
