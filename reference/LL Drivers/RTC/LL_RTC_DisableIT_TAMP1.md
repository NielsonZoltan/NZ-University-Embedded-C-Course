---
tags: [reference, function, ll, module-rtc]
status: stub
gen: c96b1aec517f
---
# LL_RTC_DisableIT_TAMP1

**Disable tamper 1 interrupt.**

```c
void LL_RTC_DisableIT_TAMP1(TAMP_TypeDef *TAMPx);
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
