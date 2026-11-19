---
tags: [reference, function, ll, module-rtc]
status: stub
gen: da36f368aac8
---
# LL_RTC_IsEnabledIT_SSRU

**Check if SSR Underflow interrupt is enabled or not**

```c
uint32_t LL_RTC_IsEnabledIT_SSRU(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `RTC_CR` `SSRUIE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
