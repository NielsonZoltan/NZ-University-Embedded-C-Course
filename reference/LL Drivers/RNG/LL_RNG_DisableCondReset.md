---
tags: [reference, function, ll, module-rng]
status: stub
gen: ed8755b2c4cf
---
# LL_RNG_DisableCondReset

**Reset RNG Conditioning Soft Reset bit**

```c
void LL_RNG_DisableCondReset(RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
None

## Registers it touches
- [[RNG_CR]] (`CR` `CONDRST`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
