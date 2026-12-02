---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 5ad4d49e17d4
---
# LL_RCC_PLLSAI1_ConfigDomain_ADC

**Configure PLLSAI1 used for ADC domain clock**

```c
void LL_RCC_PLLSAI1_ConfigDomain_ADC(uint32_t Source, uint32_t PLLM, uint32_t PLLN, uint32_t PLLR);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_PLLSOURCE_NONE LL_RCC_PLLSOURCE_MSI LL_RCC_PLLSOURCE_HSI LL_RCC_PLLSOURCE_HSE
- `PLLM`: This parameter can be one of the following values: LL_RCC_PLLSAI1M_DIV_1 LL_RCC_PLLSAI1M_DIV_2 LL_RCC_PLLSAI1M_DIV_3 LL_RCC_PLLSAI1M_DIV_4 LL_RCC_PLLSAI1M_DIV_5 LL_RCC_PLLSAI1M_DIV_6 LL_RCC_PLLSAI1M_DIV_7 LL_RCC_PLLSAI1M_DIV_8 LL_RCC_PLLSAI1M_DIV_9 LL_RCC_PLLSAI1M_DIV_10 LL_RCC_PLLSAI1M_DIV_11 LL_RCC_PLLSAI1M_DIV_12 LL_RCC_PLLSAI1M_DIV_13 LL_RCC_PLLSAI1M_DIV_14 LL_RCC_PLLSAI1M_DIV_15 LL_RCC_PLLSAI1M_DIV_16
- `PLLN`: Between 8 and 86 or 127 depending on devices
- `PLLR`: This parameter can be one of the following values: LL_RCC_PLLSAI1R_DIV_2 LL_RCC_PLLSAI1R_DIV_4 LL_RCC_PLLSAI1R_DIV_6 LL_RCC_PLLSAI1R_DIV_8

## Returns
None

## Notes from ST
- PLL Source can be written only when PLL, PLLSAI1 and PLLSAI2 (*) are disabled.
- PLLSAI1M/PLLSAI1N/PLLSAI1R can be written only when PLLSAI1 is disabled.
- This can be selected for ADC

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1R`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
