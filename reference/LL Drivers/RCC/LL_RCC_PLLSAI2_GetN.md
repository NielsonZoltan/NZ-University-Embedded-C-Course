---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 473f02b4d5b4
---
# LL_RCC_PLLSAI2_GetN

**Get SAI2PLL multiplication factor for VCO**

```c
uint32_t LL_RCC_PLLSAI2_GetN(void);
```

## Returns
Between 8 and 86 or 127 depending on devices

## Registers it touches
- `PLLSAI2CFGR` `PLLSAI2N`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
