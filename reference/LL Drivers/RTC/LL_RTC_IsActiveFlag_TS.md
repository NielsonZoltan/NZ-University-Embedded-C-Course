---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 7521ea081ce0
---
# LL_RTC_IsActiveFlag_TS

**Get Time-stamp flag**

```c
uint32_t LL_RTC_IsActiveFlag_TS(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `RTC_SR` `TSF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
