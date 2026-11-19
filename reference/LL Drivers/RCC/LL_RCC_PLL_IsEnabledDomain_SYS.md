---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 26e3474f40b7
---
# LL_RCC_PLL_IsEnabledDomain_SYS

**Check if PLL output mapped on SYSCLK domain clock is enabled**

```c
uint32_t LL_RCC_PLL_IsEnabledDomain_SYS(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_PLLCFGR.PLLREN]] (`PLLCFGR` `PLLREN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
