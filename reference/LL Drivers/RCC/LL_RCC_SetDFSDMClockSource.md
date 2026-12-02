---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 2fdf60795444
---
# LL_RCC_SetDFSDMClockSource

**Configure DFSDM Kernel clock source**

```c
void LL_RCC_SetDFSDMClockSource(uint32_t DFSDMxSource);
```

## Parameters
- `DFSDMxSource`: This parameter can be one of the following values: LL_RCC_DFSDM1_CLKSOURCE_PCLK2 LL_RCC_DFSDM1_CLKSOURCE_SYSCLK

## Returns
None

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `DFSDM1SEL`)
- [[RCC_CCIPR]] (`CCIPR` `DFSDM1SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
