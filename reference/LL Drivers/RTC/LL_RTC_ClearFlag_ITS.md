---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 7732cdb89f18
---
# LL_RTC_ClearFlag_ITS

**Clear Internal Time-stamp flag**

```c
void LL_RTC_ClearFlag_ITS(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_SCR` `CITSF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
