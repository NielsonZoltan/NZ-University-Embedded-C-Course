---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 748bd99c3d10
---
# LL_RCC_GetLPTIMClockSource

**Get LPTIMx clock source**

```c
uint32_t LL_RCC_GetLPTIMClockSource(uint32_t LPTIMx);
```

## Parameters
- `LPTIMx`: This parameter can be one of the following values: LL_RCC_LPTIM1_CLKSOURCE LL_RCC_LPTIM2_CLKSOURCE

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `LPTIMxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
