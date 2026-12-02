---
tags: [reference, function, ll, module-rng]
status: stub
gen: 3b6a43589420
---
# LL_RNG_Init

**Initialize RNG registers according to the specified parameters in RNG_InitStruct.**

```c
ErrorStatus LL_RNG_Init(RNG_TypeDef *RNGx, const LL_RNG_InitTypeDef *RNG_InitStruct);
```

## Parameters
- `RNGx`: RNG Instance
- `RNG_InitStruct`: pointer to a LL_RNG_InitTypeDef structure that contains the configuration information for the specified RNG peripheral.

## Returns
An ErrorStatus enumeration value: - SUCCESS: RNG registers are initialized according to RNG_InitStruct content - ERROR: not applicable

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.c`
