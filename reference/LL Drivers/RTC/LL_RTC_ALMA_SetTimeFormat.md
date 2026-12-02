---
tags: [reference, function, ll, module-rtc]
status: stub
gen: aa26c98b641e
---
# LL_RTC_ALMA_SetTimeFormat

**Set Alarm A time format (AM/24-hour or PM notation)**

```c
void LL_RTC_ALMA_SetTimeFormat(RTC_TypeDef *RTCx, uint32_t TimeFormat);
```

## Parameters
- `RTCx`: RTC Instance
- `TimeFormat`: This parameter can be one of the following values: LL_RTC_ALMA_TIME_FORMAT_AM LL_RTC_ALMA_TIME_FORMAT_PM

## Returns
None

## Registers it touches
- `RTC_ALRMAR` `PM`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
