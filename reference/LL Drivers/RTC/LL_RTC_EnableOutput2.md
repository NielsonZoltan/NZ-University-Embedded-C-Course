---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d25c17f344ed
---
# LL_RTC_EnableOutput2

**Enable RTC_OUT2 output**

```c
void LL_RTC_EnableOutput2(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- RTC_OUT2 mapping depends on both OSEL (@ref LL_RTC_SetAlarmOutEvent) and COE (@ref LL_RTC_CAL_SetOutputFreq) settings.
- RTC_OUT2 isn't available ins VBAT mode.

## Registers it touches
- `RTC_CR` `OUT2EN`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
