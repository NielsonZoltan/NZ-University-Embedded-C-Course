---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 29cfa7ff13c5
---
# LL_RCC_PLLSAI2_GetP

**Get SAI2PLL division factor for PLLSAI2P**

```c
uint32_t LL_RCC_PLLSAI2_GetP(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for PLLSAI2CLK (SAI1 or SAI2 clock).

## Registers it touches
- `PLLSAI2CFGR` `PLLSAI2PDIV`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
