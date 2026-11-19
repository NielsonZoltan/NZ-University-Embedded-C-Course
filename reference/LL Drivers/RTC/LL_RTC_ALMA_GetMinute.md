---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 46ed844ba2a1
---
# LL_RTC_ALMA_GetMinute

**Get ALARM A Minutes in BCD format**

```c
uint32_t LL_RTC_ALMA_GetMinute(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Value between Min_Data=0x00 and Max_Data=0x59

## Notes from ST
- helper macro __LL_RTC_CONVERT_BCD2BIN is available to convert Minutes from BCD to Binary format

## Registers it touches
- `RTC_ALRMAR` `MNU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
