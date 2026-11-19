---
tags: [reference, function, hal, module-rng]
status: stub
gen: e29d03cb801b
---
# HAL_RNG_GetRandomNumber

**Returns generated random number in polling mode (Obsolete) Use HAL_RNG_GenerateRandomNumber() API instead.**

```c
uint32_t HAL_RNG_GetRandomNumber(RNG_HandleTypeDef *hrng);
```

## Parameters
- `hrng`: pointer to a RNG_HandleTypeDef structure that contains the configuration information for RNG.

## Returns
Random value

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
