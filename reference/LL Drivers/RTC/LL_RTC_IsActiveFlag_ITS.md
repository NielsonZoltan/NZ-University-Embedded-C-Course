---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 74bbb2ae26a6
---
# LL_RTC_IsActiveFlag_ITS

**Get Internal Time-stamp flag**

```c
uint32_t LL_RTC_IsActiveFlag_ITS(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `RTC_SR` `ITSF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
