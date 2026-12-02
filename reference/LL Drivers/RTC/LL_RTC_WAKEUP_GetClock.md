---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 4b6764874deb
---
# LL_RTC_WAKEUP_GetClock

**Get Wakeup clock**

```c
uint32_t LL_RTC_WAKEUP_GetClock(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `RTC_CR` `WUCKSEL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
