---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 3c353abb72e8
---
# LL_RTC_SetHourFormat

**Set Hours format (24 hour/day or AM/PM hour format)**

```c
void LL_RTC_SetHourFormat(RTC_TypeDef *RTCx, uint32_t HourFormat);
```

## Parameters
- `RTCx`: RTC Instance
- `HourFormat`: This parameter can be one of the following values: LL_RTC_HOURFORMAT_24HOUR LL_RTC_HOURFORMAT_AMPM

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- It can be written in initialization mode only (@ref LL_RTC_EnableInitMode function)

## Registers it touches
- `RTC_CR` `FMT`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
