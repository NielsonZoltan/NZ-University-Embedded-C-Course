---
tags: [reference, function, ll, module-rng]
status: stub
gen: c345475ffcca
---
# LL_RNG_GetConfig2

**Get RNG Config2 Configuration field value**

```c
uint32_t LL_RNG_GetConfig2(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
Returned Value expressed on 3 bits : Value between 0 and 0x7

## Registers it touches
- [[RNG_CR]] (`CR` `RNG_CONFIG2`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
