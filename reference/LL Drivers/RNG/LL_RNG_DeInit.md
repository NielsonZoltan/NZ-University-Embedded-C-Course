---
tags: [reference, function, ll, module-rng]
status: stub
gen: b532d9337cda
---
# LL_RNG_DeInit

**De-initialize RNG registers (Registers restored to their default values).**

```c
ErrorStatus LL_RNG_DeInit(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: RNG registers are de-initialized - ERROR: not applicable

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.c`
