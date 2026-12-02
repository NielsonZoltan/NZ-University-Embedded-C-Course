---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 434f06ba83b3
---
# LL_RCC_PLLSAI1_GetQ

**Get SAI1PLL division factor for PLLSAI1Q**

```c
uint32_t LL_RCC_PLLSAI1_GetQ(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used PLL48M2CLK selected for USB, RNG, SDMMC (48 MHz clock)

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1Q`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
