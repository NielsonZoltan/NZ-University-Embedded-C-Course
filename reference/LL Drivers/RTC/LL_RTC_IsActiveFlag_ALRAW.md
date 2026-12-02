---
tags: [reference, function, ll, module-rtc]
status: stub
gen: a5dcb33243aa
---
# LL_RTC_IsActiveFlag_ALRAW

**Get Alarm A write flag**

```c
uint32_t LL_RTC_IsActiveFlag_ALRAW(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `ISR` `ALRAWF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
