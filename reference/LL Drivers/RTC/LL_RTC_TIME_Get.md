---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 11d3e512151a
---
# LL_RTC_TIME_Get

**Get time (hour, minute and second) in BCD format**

```c
uint32_t LL_RTC_TIME_Get(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Combination of hours, minutes and seconds (Format: 0x00HHMMSS).

## Notes from ST
- if RTC shadow registers are not bypassed (BYPSHAD=0), need to check if RSF flag is set before reading this bit
- Read either RTC_SSR or RTC_TR locks the values in the higher-order calendar shadow registers until RTC_DR is read (LL_RTC_ReadReg(RTC, DR)).
- helper macros __LL_RTC_GET_HOUR, __LL_RTC_GET_MINUTE and __LL_RTC_GET_SECOND are available to get independently each parameter.

## Registers it touches
- `RTC_TR` `SU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
