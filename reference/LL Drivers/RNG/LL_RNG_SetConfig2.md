---
tags: [reference, function, ll, module-rng]
status: stub
gen: 37ad92d166a2
---
# LL_RNG_SetConfig2

**Set RNG Config2 Configuration field value**

```c
void LL_RNG_SetConfig2(RNG_TypeDef *RNGx, uint32_t Config2);
```

## Parameters
- `RNGx`: RNG Instance
- `Config2`: Value between 0 and 0x7

## Returns
None

## Registers it touches
- [[RNG_CR]] (`CR` `RNG_CONFIG2`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
