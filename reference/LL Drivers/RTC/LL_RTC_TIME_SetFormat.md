---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 0824a5f50388
---
# LL_RTC_TIME_SetFormat

**Set time format (AM/24-hour or PM notation)**

```c
void LL_RTC_TIME_SetFormat(RTC_TypeDef *RTCx, uint32_t TimeFormat);
```

## Parameters
- `RTCx`: RTC Instance
- `TimeFormat`: This parameter can be one of the following values: LL_RTC_TIME_FORMAT_AM_OR_24 LL_RTC_TIME_FORMAT_PM

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- It can be written in initialization mode only (@ref LL_RTC_EnableInitMode function)

## Registers it touches
- `RTC_TR` `PM`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
