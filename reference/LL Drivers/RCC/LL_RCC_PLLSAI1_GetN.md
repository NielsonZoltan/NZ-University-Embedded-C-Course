---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 02aa90743a37
---
# LL_RCC_PLLSAI1_GetN

**Get SAI1PLL multiplication factor for VCO**

```c
uint32_t LL_RCC_PLLSAI1_GetN(void);
```

## Returns
Between 8 and 86 or 127 depending on devices

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1N`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
