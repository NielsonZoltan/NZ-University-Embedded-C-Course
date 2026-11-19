---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f2d456acb126
---
# LL_RCC_PLL_ConfigDomain_SYS

**Configure PLL used for SYSCLK Domain**

```c
void LL_RCC_PLL_ConfigDomain_SYS(uint32_t Source, uint32_t PLLM, uint32_t PLLN, uint32_t PLLR);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_PLLSOURCE_NONE LL_RCC_PLLSOURCE_MSI LL_RCC_PLLSOURCE_HSI LL_RCC_PLLSOURCE_HSE
- `PLLM`: This parameter can be one of the following values: LL_RCC_PLLM_DIV_1 LL_RCC_PLLM_DIV_2 LL_RCC_PLLM_DIV_3 LL_RCC_PLLM_DIV_4 LL_RCC_PLLM_DIV_5 LL_RCC_PLLM_DIV_6 LL_RCC_PLLM_DIV_7 LL_RCC_PLLM_DIV_8 LL_RCC_PLLM_DIV_9 (*) LL_RCC_PLLM_DIV_10 (*) LL_RCC_PLLM_DIV_11 (*) LL_RCC_PLLM_DIV_12 (*) LL_RCC_PLLM_DIV_13 (*) LL_RCC_PLLM_DIV_14 (*) LL_RCC_PLLM_DIV_15 (*) LL_RCC_PLLM_DIV_16 (*) (*) value not defined in all devices.
- `PLLN`: Between 8 and 86 or 127 depending on devices
- `PLLR`: This parameter can be one of the following values: LL_RCC_PLLR_DIV_2 LL_RCC_PLLR_DIV_4 LL_RCC_PLLR_DIV_6 LL_RCC_PLLR_DIV_8

## Returns
None

## Notes from ST
- PLL Source and PLLM Divider can be written only when PLL, PLLSAI1 and PLLSAI2 (*) are disabled.
- PLLN/PLLR can be written only when PLL is disabled.

## Registers it touches
- [[RCC_PLLCFGR.PLLR]] (`PLLCFGR` `PLLR`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
