---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 7699226592e3
---
# LL_RTC_TS_GetMonth

**Get Timestamp Month in BCD format**

```c
uint32_t LL_RTC_TS_GetMonth(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- helper macro __LL_RTC_CONVERT_BCD2BIN is available to convert Month from BCD to Binary format

## Registers it touches
- `RTC_TSDR` `MU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
