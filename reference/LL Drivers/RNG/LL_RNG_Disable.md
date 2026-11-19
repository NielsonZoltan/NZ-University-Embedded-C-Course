---
tags: [reference, function, ll, module-rng]
status: stub
gen: e10f1e442dad
---
# LL_RNG_Disable

**Disable Random Number Generation**

```c
void LL_RNG_Disable(RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
None

## Registers it touches
- [[RNG_CR.RNGEN]] (`CR` `RNGEN`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
