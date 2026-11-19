---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 8f9cc9c24240
---
# LL_RCC_PLL_DisableDomain_SAI

**Disable PLL output mapped on SAI domain clock**

```c
void LL_RCC_PLL_DisableDomain_SAI(void);
```

## Returns
None

## Notes from ST
- Cannot be disabled if the PLL clock is used as the system clock
- In order to save power, when the PLLCLK of the PLL is not used, should be 0

## Registers it touches
- [[RCC_PLLCFGR.PLLPEN]] (`PLLCFGR` `PLLPEN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
