---
tags: [reference, function, ll, module-rtc]
status: stub
gen: f58ad66b1df9
---
# LL_RTC_ALMA_SetMask

**Specify the Alarm A masks.**

```c
void LL_RTC_ALMA_SetMask(RTC_TypeDef *RTCx, uint32_t Mask);
```

## Parameters
- `RTCx`: RTC Instance
- `Mask`: This parameter can be a combination of the following values: LL_RTC_ALMA_MASK_NONE LL_RTC_ALMA_MASK_DATEWEEKDAY LL_RTC_ALMA_MASK_HOURS LL_RTC_ALMA_MASK_MINUTES LL_RTC_ALMA_MASK_SECONDS LL_RTC_ALMA_MASK_ALL

## Returns
None

## Registers it touches
- `RTC_ALRMAR` `MSK1`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
