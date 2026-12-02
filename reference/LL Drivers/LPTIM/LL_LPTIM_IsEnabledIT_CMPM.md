---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 20ba1b6390d6
---
# LL_LPTIM_IsEnabledIT_CMPM

**Indicates whether the compare match interrupt (CMPMIE) is enabled.**

```c
uint32_t LL_LPTIM_IsEnabledIT_CMPM(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPTIM1_IER.CMPMIE]] (`IER` `CMPMIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
