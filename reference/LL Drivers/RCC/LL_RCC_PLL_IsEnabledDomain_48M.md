---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 428b32b9c9ff
---
# LL_RCC_PLL_IsEnabledDomain_48M

**Check if PLL output mapped on 48MHz domain clock is enabled**

```c
uint32_t LL_RCC_PLL_IsEnabledDomain_48M(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_PLLCFGR.PLLQEN]] (`PLLCFGR` `PLLQEN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
