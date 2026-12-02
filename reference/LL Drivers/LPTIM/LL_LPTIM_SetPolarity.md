---
tags: [reference, function, ll, module-lptim]
status: stub
gen: c57d42c16d07
---
# LL_LPTIM_SetPolarity

**Set output polarity**

```c
void LL_LPTIM_SetPolarity(LPTIM_TypeDef *LPTIMx, uint32_t Polarity);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `Polarity`: This parameter can be one of the following values: LL_LPTIM_OUTPUT_POLARITY_REGULAR LL_LPTIM_OUTPUT_POLARITY_INVERSE

## Returns
None

## Registers it touches
- [[LPTIM1_CFGR.WAVPOL]] (`CFGR` `WAVPOL`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
