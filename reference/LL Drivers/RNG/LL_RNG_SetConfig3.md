---
tags: [reference, function, ll, module-rng]
status: stub
gen: e4a61c8cd3a9
---
# LL_RNG_SetConfig3

**Set RNG Config3 Configuration field value**

```c
void LL_RNG_SetConfig3(RNG_TypeDef *RNGx, uint32_t Config3);
```

## Parameters
- `RNGx`: RNG Instance
- `Config3`: Value between 0 and 0xF

## Returns
None

## Registers it touches
- [[RNG_CR]] (`CR` `RNG_CONFIG3`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
