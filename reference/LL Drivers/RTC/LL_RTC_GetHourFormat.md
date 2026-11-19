---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 0bece9cad68c
---
# LL_RTC_GetHourFormat

**Get Hours format (24 hour/day or AM/PM hour format)**

```c
uint32_t LL_RTC_GetHourFormat(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `RTC_CR` `FMT`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
