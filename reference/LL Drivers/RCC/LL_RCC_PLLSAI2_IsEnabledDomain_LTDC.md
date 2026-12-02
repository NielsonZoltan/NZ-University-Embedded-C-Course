---
tags: [reference, function, ll, module-rcc]
status: stub
gen: e9e2d08a4d25
---
# LL_RCC_PLLSAI2_IsEnabledDomain_LTDC

**Check if PLLSAI2 output mapped on LTDC domain clock is enabled**

```c
uint32_t LL_RCC_PLLSAI2_IsEnabledDomain_LTDC(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `PLLSAI2CFGR` `PLLSAI2REN`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
