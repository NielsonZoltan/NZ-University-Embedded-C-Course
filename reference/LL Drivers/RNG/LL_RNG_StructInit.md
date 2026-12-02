---
tags: [reference, function, ll, module-rng]
status: stub
gen: a7f136443620
---
# LL_RNG_StructInit

**Set each @ref LL_RNG_InitTypeDef field to default value.**

```c
void LL_RNG_StructInit(LL_RNG_InitTypeDef *RNG_InitStruct);
```

## Parameters
- `RNG_InitStruct`: pointer to a @ref LL_RNG_InitTypeDef structure whose fields will be set to default values.

## Returns
None

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.c`
