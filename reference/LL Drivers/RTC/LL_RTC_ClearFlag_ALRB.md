---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 31d1360238af
---
# LL_RTC_ClearFlag_ALRB

**Clear Alarm B flag**

```c
void LL_RTC_ClearFlag_ALRB(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_SCR` `CALRBF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
