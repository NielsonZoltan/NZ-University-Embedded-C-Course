---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 640da3be6bfe
---
# LL_RCC_PLLSAI1_IsEnabledDomain_ADC

**Check if PLLSAI1 output mapped on ADC domain clock is enabled**

```c
uint32_t LL_RCC_PLLSAI1_IsEnabledDomain_ADC(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `PLLSAI1CFGR` `PLLSAI1REN`

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
