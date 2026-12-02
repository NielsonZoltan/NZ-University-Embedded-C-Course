---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 5f12074d5120
---
# LL_RCC_PLLSAI2_ConfigDomain_LTDC

**Configure PLLSAI2 used for LTDC domain clock**

```c
void LL_RCC_PLLSAI2_ConfigDomain_LTDC(uint32_t Source, uint32_t PLLM, uint32_t PLLN, uint32_t PLLR, uint32_t PLLDIVR);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_PLLSOURCE_NONE LL_RCC_PLLSOURCE_MSI LL_RCC_PLLSOURCE_HSI LL_RCC_PLLSOURCE_HSE
- `PLLM`: This parameter can be one of the following values: LL_RCC_PLLSAI2M_DIV_1 LL_RCC_PLLSAI2M_DIV_2 LL_RCC_PLLSAI2M_DIV_3 LL_RCC_PLLSAI2M_DIV_4 LL_RCC_PLLSAI2M_DIV_5 LL_RCC_PLLSAI2M_DIV_6 LL_RCC_PLLSAI2M_DIV_7 LL_RCC_PLLSAI2M_DIV_8 LL_RCC_PLLSAI2M_DIV_9 LL_RCC_PLLSAI2M_DIV_10 LL_RCC_PLLSAI2M_DIV_11 LL_RCC_PLLSAI2M_DIV_12 LL_RCC_PLLSAI2M_DIV_13 LL_RCC_PLLSAI2M_DIV_14 LL_RCC_PLLSAI2M_DIV_15 LL_RCC_PLLSAI2M_DIV_16
- `PLLN`: Between 8 and 127
- `PLLR`: This parameter can be one of the following values: LL_RCC_PLLSAI2R_DIV_2 LL_RCC_PLLSAI2R_DIV_4 LL_RCC_PLLSAI2R_DIV_6 LL_RCC_PLLSAI2R_DIV_8
- `PLLDIVR`: This parameter can be one of the following values: LL_RCC_PLLSAI2DIVR_DIV_2 LL_RCC_PLLSAI2DIVR_DIV_4 LL_RCC_PLLSAI2DIVR_DIV_8 LL_RCC_PLLSAI2DIVR_DIV_16

## Returns
None

## Notes from ST
- PLL Source can be written only when PLL, PLLSAI1 and PLLSAI2 (*) are disabled.
- PLLSAI2M/PLLSAI2N/PLLSAI2R can be written only when PLLSAI2 is disabled.
- This can be selected for LTDC

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `PLLSAI2DIVR`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
