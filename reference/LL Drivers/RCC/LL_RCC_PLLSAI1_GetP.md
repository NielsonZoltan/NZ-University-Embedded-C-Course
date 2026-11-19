---
tags: [reference, function, ll, module-rcc]
status: stub
gen: ae4eecdf4eaf
---
# LL_RCC_PLLSAI1_GetP

**Get SAI1PLL division factor for PLLSAI1P**

```c
uint32_t LL_RCC_PLLSAI1_GetP(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for PLLSAI1CLK (SAI1 or SAI2 (*) clock).

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1PDIV`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
