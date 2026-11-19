---
tags: [reference, function, ll, module-rtc]
status: stub
gen: b1559df72a2c
---
# LL_RTC_GetAlarmOutEvent

**Get the flag to be routed to RTC_ALARM output**

```c
uint32_t LL_RTC_GetAlarmOutEvent(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `RTC_CR` `OSEL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
