---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 1a30292d901f
---
# LL_RTC_TAMPER_GetSamplingFreq

**Get Tamper sampling frequency**

```c
uint32_t LL_RTC_TAMPER_GetSamplingFreq(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `TAMP_FLTCR` `TAMPFREQ`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
