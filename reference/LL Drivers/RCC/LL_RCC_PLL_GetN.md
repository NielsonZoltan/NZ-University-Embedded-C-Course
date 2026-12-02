---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 817955d1bf8a
---
# LL_RCC_PLL_GetN

**Get Main PLL multiplication factor for VCO**

```c
uint32_t LL_RCC_PLL_GetN(void);
```

## Returns
Between 8 and 86 or 127 depending on devices

## Registers it touches
- [[RCC_PLLCFGR.PLLN]] (`PLLCFGR` `PLLN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
