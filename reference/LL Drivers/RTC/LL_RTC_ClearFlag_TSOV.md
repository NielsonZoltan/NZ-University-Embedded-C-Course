---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 8f558925adb9
---
# LL_RTC_ClearFlag_TSOV

**Clear Time-stamp overflow flag**

```c
void LL_RTC_ClearFlag_TSOV(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_SCR` `CTSOVF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
