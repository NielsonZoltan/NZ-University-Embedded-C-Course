---
tags: [reference, function, ll, module-rtc]
status: stub
gen: ef0f4612cb50
---
# LL_RTC_EnableIT_TAMP1

**Enable tamper 1 interrupt.**

```c
void LL_RTC_EnableIT_TAMP1(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
None

## Registers it touches
- `TAMP_IER` `TAMP1IE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
