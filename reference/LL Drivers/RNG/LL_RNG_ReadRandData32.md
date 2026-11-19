---
tags: [reference, function, ll, module-rng]
status: stub
gen: 1f6cb729e2c4
---
# LL_RNG_ReadRandData32

**Return32-bit Random Number value**

```c
uint32_t LL_RNG_ReadRandData32(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
Generated 32-bit random value

## Registers it touches
- [[RNG_DR.RNDATA]] (`DR` `RNDATA`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
