---
tags: [reference, function, hal, module-rng]
status: stub
gen: 05fde1ef0b6d
---
# HAL_RNG_DeInit

**DeInitializes the RNG peripheral.**

```c
HAL_StatusTypeDef HAL_RNG_DeInit(RNG_HandleTypeDef *hrng);
```

## Parameters
- `hrng`: pointer to a RNG_HandleTypeDef structure that contains the configuration information for RNG.

## Returns
HAL status

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
