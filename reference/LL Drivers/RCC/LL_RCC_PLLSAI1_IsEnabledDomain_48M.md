---
tags: [reference, function, ll, module-rcc]
status: stub
gen: e1da3ea80764
---
# LL_RCC_PLLSAI1_IsEnabledDomain_48M

**Check if PLLSAI1 output mapped on SAI domain clock is enabled**

```c
uint32_t LL_RCC_PLLSAI1_IsEnabledDomain_48M(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1QEN`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
