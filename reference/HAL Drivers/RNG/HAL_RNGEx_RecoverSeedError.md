---
tags: [reference, function, hal, module-rng]
status: stub
gen: 9185cd554f0c
---
# HAL_RNGEx_RecoverSeedError

**RNG sequence to recover from a seed error**

```c
HAL_StatusTypeDef HAL_RNGEx_RecoverSeedError(RNG_HandleTypeDef *hrng);
```

## Parameters
- `hrng`: : pointer to a RNG_HandleTypeDef structure.

## Returns
HAL status

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng_ex.c`
