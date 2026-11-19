---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 7f7757c21859
---
# LL_RTC_ALMB_GetSecond

**Get ALARM B Seconds in BCD format**

```c
uint32_t LL_RTC_ALMB_GetSecond(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data=0x00 and Max_Data=0x59

## Notes from ST
- helper macro __LL_RTC_CONVERT_BCD2BIN is available to convert Seconds from BCD to Binary format

## Registers it touches
- `RTC_ALRMBR` `SU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
