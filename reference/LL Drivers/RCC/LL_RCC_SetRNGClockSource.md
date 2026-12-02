---
tags: [reference, function, ll, module-rcc]
status: stub
gen: a1201d52a44f
---
# LL_RCC_SetRNGClockSource

**Configure RNG clock source**

```c
void LL_RCC_SetRNGClockSource(uint32_t RNGxSource);
```

## Parameters
- `RNGxSource`: This parameter can be one of the following values: LL_RCC_RNG_CLKSOURCE_NONE (*) LL_RCC_RNG_CLKSOURCE_HSI48 (*) LL_RCC_RNG_CLKSOURCE_PLLSAI1 (*) LL_RCC_RNG_CLKSOURCE_PLL LL_RCC_RNG_CLKSOURCE_MSI (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR.CLK48SEL]] (`CCIPR` `CLK48SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
