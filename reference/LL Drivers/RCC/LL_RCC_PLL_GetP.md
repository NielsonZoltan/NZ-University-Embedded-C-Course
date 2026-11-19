---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 34235b4ed9e5
---
# LL_RCC_PLL_GetP

**Get Main PLL division factor for PLLP**

```c
uint32_t LL_RCC_PLL_GetP(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for PLLSAI3CLK (SAI1 and SAI2 clock)

## Registers it touches
- [[RCC_PLLCFGR.PLLPDIV]] (`PLLCFGR` `PLLPDIV`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
