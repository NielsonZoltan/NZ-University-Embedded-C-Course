---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 6104832babac
---
# LL_RCC_PLLSAI1_GetR

**Get PLLSAI1 division factor for PLLSAIR**

```c
uint32_t LL_RCC_PLLSAI1_GetR(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- Used for PLLADC1CLK (ADC clock)

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1R`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
