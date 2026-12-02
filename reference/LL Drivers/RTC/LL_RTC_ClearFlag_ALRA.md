---
tags: [reference, function, ll, module-rtc]
status: stub
gen: b9d0f574e1f1
---
# LL_RTC_ClearFlag_ALRA

**Clear Alarm A flag**

```c
void LL_RTC_ClearFlag_ALRA(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_SCR` `CALRAF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
