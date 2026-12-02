---
tags: [reference, function, ll, module-rtc]
status: stub
gen: b398c0c9d034
---
# LL_RTC_EnableIT_TAMP2

**Enable tamper 2 interrupt.**

```c
void LL_RTC_EnableIT_TAMP2(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
None

## Registers it touches
- `TAMP_IER` `TAMP2IE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
