---
tags: [reference, function, ll, module-rtc]
status: stub
gen: c5a62ce44150
---
# LL_RTC_CAL_IsPulseInserted

**Check if one RTCCLK has been inserted or not every 2exp11 pulses (frequency increased by 488.5 ppm)**

```c
uint32_t LL_RTC_CAL_IsPulseInserted(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `RTC_CALR` `CALP`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
