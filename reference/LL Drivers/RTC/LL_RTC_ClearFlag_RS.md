---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d113b5b5fd1b
---
# LL_RTC_ClearFlag_RS

**Clear Registers synchronization flag**

```c
void LL_RTC_ClearFlag_RS(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_ICSR` `RSF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
