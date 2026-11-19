---
tags: [reference, function, hal, module-rng]
status: stub
gen: 800dfb159588
---
# HAL_RNGEx_LockConfig

**RNG current configuration lock.**

```c
HAL_StatusTypeDef HAL_RNGEx_LockConfig(RNG_HandleTypeDef *hrng);
```

## Parameters
- `hrng`: pointer to a RNG_HandleTypeDef structure that contains the configuration information for RNG.

## Returns
HAL status

## Notes from ST
- This function allows to lock RNG peripheral configuration. Once locked, HW RNG reset has to be performed prior any further configuration update.

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng_ex.c`
