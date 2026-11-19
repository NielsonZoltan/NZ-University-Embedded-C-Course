---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 8894d4a68927
---
# LL_RCC_ConfigMCO

**Configure MCOx**

```c
void LL_RCC_ConfigMCO(uint32_t MCOxSource, uint32_t MCOxPrescaler);
```

## Parameters
- `MCOxSource`: This parameter can be one of the following values: LL_RCC_MCO1SOURCE_NOCLOCK LL_RCC_MCO1SOURCE_SYSCLK LL_RCC_MCO1SOURCE_MSI LL_RCC_MCO1SOURCE_HSI LL_RCC_MCO1SOURCE_HSE LL_RCC_MCO1SOURCE_HSI48 (*) LL_RCC_MCO1SOURCE_PLLCLK LL_RCC_MCO1SOURCE_LSI LL_RCC_MCO1SOURCE_LSE (*) value not defined in all devices.
- `MCOxPrescaler`: This parameter can be one of the following values: LL_RCC_MCO1_DIV_1 LL_RCC_MCO1_DIV_2 LL_RCC_MCO1_DIV_4 LL_RCC_MCO1_DIV_8 LL_RCC_MCO1_DIV_16

## Returns
None

## Registers it touches
- [[RCC_CFGR.MCOPRE]] (`CFGR` `MCOPRE`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
