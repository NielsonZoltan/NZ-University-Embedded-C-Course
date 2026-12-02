---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 31c92086d4ed
---
# LL_RCC_PLLSAI1_ConfigDomain_48M

**Configure PLLSAI1 used for 48Mhz domain clock**

```c
void LL_RCC_PLLSAI1_ConfigDomain_48M(uint32_t Source, uint32_t PLLM, uint32_t PLLN, uint32_t PLLQ);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_PLLSOURCE_NONE LL_RCC_PLLSOURCE_MSI LL_RCC_PLLSOURCE_HSI LL_RCC_PLLSOURCE_HSE
- `PLLM`: This parameter can be one of the following values: LL_RCC_PLLSAI1M_DIV_1 LL_RCC_PLLSAI1M_DIV_2 LL_RCC_PLLSAI1M_DIV_3 LL_RCC_PLLSAI1M_DIV_4 LL_RCC_PLLSAI1M_DIV_5 LL_RCC_PLLSAI1M_DIV_6 LL_RCC_PLLSAI1M_DIV_7 LL_RCC_PLLSAI1M_DIV_8 LL_RCC_PLLSAI1M_DIV_9 LL_RCC_PLLSAI1M_DIV_10 LL_RCC_PLLSAI1M_DIV_11 LL_RCC_PLLSAI1M_DIV_12 LL_RCC_PLLSAI1M_DIV_13 LL_RCC_PLLSAI1M_DIV_14 LL_RCC_PLLSAI1M_DIV_15 LL_RCC_PLLSAI1M_DIV_16
- `PLLN`: Between 8 and 86 or 127 depending on devices
- `PLLQ`: This parameter can be one of the following values: LL_RCC_PLLSAI1Q_DIV_2 LL_RCC_PLLSAI1Q_DIV_4 LL_RCC_PLLSAI1Q_DIV_6 LL_RCC_PLLSAI1Q_DIV_8

## Returns
None

## Notes from ST
- PLL Source can be written only when PLL, PLLSAI1 and PLLSAI2 (*) are disabled.
- PLLSAI1M/PLLSAI1N/PLLSAI1Q can be written only when PLLSAI1 is disabled.
- This can be selected for USB, RNG, SDMMC

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1Q`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
