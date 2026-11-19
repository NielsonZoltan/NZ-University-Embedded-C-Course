---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 9a95b5d4f130
---
# LL_RTC_IsTamperOutputEnabled

**Check if tamper output is enabled or not.**

```c
uint32_t LL_RTC_IsTamperOutputEnabled(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `RTC_CR` `TAMPOE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
