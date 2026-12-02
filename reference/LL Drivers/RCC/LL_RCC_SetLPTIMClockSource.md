---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 20af40703946
---
# LL_RCC_SetLPTIMClockSource

**Configure LPTIMx clock source**

```c
void LL_RCC_SetLPTIMClockSource(uint32_t LPTIMxSource);
```

## Parameters
- `LPTIMxSource`: This parameter can be one of the following values: LL_RCC_LPTIM1_CLKSOURCE_PCLK1 LL_RCC_LPTIM1_CLKSOURCE_LSI LL_RCC_LPTIM1_CLKSOURCE_HSI LL_RCC_LPTIM1_CLKSOURCE_LSE LL_RCC_LPTIM2_CLKSOURCE_PCLK1 LL_RCC_LPTIM2_CLKSOURCE_LSI LL_RCC_LPTIM2_CLKSOURCE_HSI LL_RCC_LPTIM2_CLKSOURCE_LSE

## Returns
None

## Registers it touches
- [[RCC_CCIPR]] (`CCIPR` `LPTIMxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
