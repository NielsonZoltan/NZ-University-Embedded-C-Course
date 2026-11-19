---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 3ef1bc0125b8
---
# LL_RCC_PLL_IsEnabledDomain_SAI

**Check if PLL output mapped on SAI domain clock is enabled**

```c
uint32_t LL_RCC_PLL_IsEnabledDomain_SAI(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_PLLCFGR.PLLPEN]] (`PLLCFGR` `PLLPEN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
