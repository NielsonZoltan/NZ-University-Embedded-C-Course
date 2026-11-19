---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 96b0de44e34e
---
# LL_RCC_PLL_GetMainSource

**Get the oscillator used as PLL clock source.**

```c
uint32_t LL_RCC_PLL_GetMainSource(void);
```

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RCC_PLLCFGR.PLLSRC]] (`PLLCFGR` `PLLSRC`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
