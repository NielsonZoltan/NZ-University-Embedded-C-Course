---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 62a41ebd896f
---
# LL_RCC_PLL_GetQ

**Get Main PLL division factor for PLLQ**

```c
uint32_t LL_RCC_PLL_GetQ(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for PLL48M1CLK selected for USB, RNG, SDMMC (48 MHz clock)

## Registers it touches
- [[RCC_PLLCFGR.PLLQ]] (`PLLCFGR` `PLLQ`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
