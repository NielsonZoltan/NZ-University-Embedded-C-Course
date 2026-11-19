---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 2bdf0b44b19f
---
# LL_RTC_ALMB_SetMask

**Specify the Alarm B masks.**

```c
void LL_RTC_ALMB_SetMask(RTC_TypeDef *RTCx, uint32_t Mask);
```

## Parameters
- `RTCx`: RTC Instance
- `Mask`: This parameter can be a combination of the following values: LL_RTC_ALMB_MASK_NONE LL_RTC_ALMB_MASK_DATEWEEKDAY LL_RTC_ALMB_MASK_HOURS LL_RTC_ALMB_MASK_MINUTES LL_RTC_ALMB_MASK_SECONDS LL_RTC_ALMB_MASK_ALL

## Returns
None

## Registers it touches
- `RTC_ALRMBR` `MSK1`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
