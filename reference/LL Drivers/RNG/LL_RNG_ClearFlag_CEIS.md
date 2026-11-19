---
tags: [reference, function, ll, module-rng]
status: stub
gen: f45af562430e
---
# LL_RNG_ClearFlag_CEIS

**Clear Clock Error interrupt Status (CEIS) Flag**

```c
void LL_RNG_ClearFlag_CEIS(RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
None

## Registers it touches
- [[RNG_SR.CEIS]] (`SR` `CEIS`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
