---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 10d5c6bde668
---
# LL_RCC_PLL_SetMainSource

**Configure PLL clock source**

```c
void LL_RCC_PLL_SetMainSource(uint32_t PLLSource);
```

## Parameters
- `PLLSource`: This parameter can be one of the following values: LL_RCC_PLLSOURCE_NONE LL_RCC_PLLSOURCE_MSI LL_RCC_PLLSOURCE_HSI LL_RCC_PLLSOURCE_HSE

## Returns
None

## Registers it touches
- [[RCC_PLLCFGR.PLLSRC]] (`PLLCFGR` `PLLSRC`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
