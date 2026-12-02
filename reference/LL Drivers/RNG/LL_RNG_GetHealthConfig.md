---
tags: [reference, function, ll, module-rng]
status: stub
gen: 53ccf266de3f
---
# LL_RNG_GetHealthConfig

**Get RNG Health Test Control**

```c
uint32_t LL_RNG_GetHealthConfig(RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
Return 32-bit RNG Health Test configuration

## Registers it touches
- `HTCR` `HTCFG`

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
