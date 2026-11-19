---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 33f04d2192cf
---
# LL_RCC_PLLSAI2_GetR

**Get SAI2PLL division factor for PLLSAI2R**

```c
uint32_t LL_RCC_PLLSAI2_GetR(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for PLLADC2CLK (ADC clock) or PLLLCDCLK (LTDC clock) depending on devices

## Registers it touches
- `PLLSAI2CFGR` `PLLSAI2R`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
