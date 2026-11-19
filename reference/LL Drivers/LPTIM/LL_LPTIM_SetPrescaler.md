---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 053e1dfcbe75
---
# LL_LPTIM_SetPrescaler

**Set actual prescaler division ratio.**

```c
void LL_LPTIM_SetPrescaler(LPTIM_TypeDef *LPTIMx, uint32_t Prescaler);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `Prescaler`: This parameter can be one of the following values: LL_LPTIM_PRESCALER_DIV1 LL_LPTIM_PRESCALER_DIV2 LL_LPTIM_PRESCALER_DIV4 LL_LPTIM_PRESCALER_DIV8 LL_LPTIM_PRESCALER_DIV16 LL_LPTIM_PRESCALER_DIV32 LL_LPTIM_PRESCALER_DIV64 LL_LPTIM_PRESCALER_DIV128

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.
- When the LPTIM is configured to be clocked by an internal clock source and the LPTIM counter is configured to be updated by active edges detected on the LPTIM external Input1, the internal clock provided to the LPTIM must be not be prescaled.

## Registers it touches
- [[LPTIM1_CFGR.PRESC]] (`CFGR` `PRESC`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
