---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 2bfdead0c74d
---
# LL_RTC_EnableAlarmPullUp

**Enable internal pull-up in output mode.**

```c
void LL_RTC_EnableAlarmPullUp(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_CR` `TAMPALRM_PU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
