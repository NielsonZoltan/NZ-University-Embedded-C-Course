---
tags: [reference, function, ll, module-lptim]
status: stub
gen: eee77fedf25b
---
# LL_LPTIM_IsEnabledIT_ARRM

**Indicates whether the autoreload match interrupt (ARRMIE) is enabled.**

```c
uint32_t LL_LPTIM_IsEnabledIT_ARRM(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPTIM1_IER.ARRMIE]] (`IER` `ARRMIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
