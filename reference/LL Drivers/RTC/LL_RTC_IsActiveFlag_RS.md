---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d2e251e00997
---
# LL_RTC_IsActiveFlag_RS

**Get Registers synchronization flag**

```c
uint32_t LL_RTC_IsActiveFlag_RS(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `RTC_ICSR` `RSF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
