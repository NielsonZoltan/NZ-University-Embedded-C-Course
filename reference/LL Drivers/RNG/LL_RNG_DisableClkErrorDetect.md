---
tags: [reference, function, ll, module-rng]
status: stub
gen: 0b1827650f22
---
# LL_RNG_DisableClkErrorDetect

**Disable RNG Clock Error Detection**

```c
void LL_RNG_DisableClkErrorDetect(RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
None

## Registers it touches
- [[RNG_CR]] (`CR` `CED`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
