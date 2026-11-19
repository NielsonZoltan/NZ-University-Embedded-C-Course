---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 6b2ac5dbb2db
---
# LL_RCC_PLLSAI2_ConfigDomain_ADC

**Configure PLLSAI2 used for ADC domain clock**

```c
void LL_RCC_PLLSAI2_ConfigDomain_ADC(uint32_t Source, uint32_t PLLM, uint32_t PLLN, uint32_t PLLR);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_PLLSOURCE_NONE LL_RCC_PLLSOURCE_MSI LL_RCC_PLLSOURCE_HSI LL_RCC_PLLSOURCE_HSE
- `PLLM`: This parameter can be one of the following values: LL_RCC_PLLM_DIV_1 LL_RCC_PLLM_DIV_2 LL_RCC_PLLM_DIV_3 LL_RCC_PLLM_DIV_4 LL_RCC_PLLM_DIV_5 LL_RCC_PLLM_DIV_6 LL_RCC_PLLM_DIV_7 LL_RCC_PLLM_DIV_8
- `PLLN`: Between 8 and 86
- `PLLR`: This parameter can be one of the following values: LL_RCC_PLLSAI2R_DIV_2 LL_RCC_PLLSAI2R_DIV_4 LL_RCC_PLLSAI2R_DIV_6 LL_RCC_PLLSAI2R_DIV_8

## Returns
None

## Notes from ST
- PLL Source and PLLM Divider can be written only when PLL, PLLSAI2 and PLLSAI2 are disabled.
- PLLSAI2N/PLLSAI2R can be written only when PLLSAI2 is disabled.
- This can be selected for ADC

## Registers it touches
- `PLLSAI2CFGR` `PLLSAI2R`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
