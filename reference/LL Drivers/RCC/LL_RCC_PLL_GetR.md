---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 1d0750ecbb3f
---
# LL_RCC_PLL_GetR

**Get Main PLL division factor for PLLR**

```c
uint32_t LL_RCC_PLL_GetR(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for PLLCLK (system clock)

## Registers it touches
- [[RCC_PLLCFGR.PLLR]] (`PLLCFGR` `PLLR`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
