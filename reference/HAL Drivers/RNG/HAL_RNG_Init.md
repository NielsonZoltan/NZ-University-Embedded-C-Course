---
tags: [reference, function, hal, module-rng]
status: stub
gen: 6f65f25f3858
---
# HAL_RNG_Init

**Initializes the RNG peripheral and creates the associated handle.**

```c
HAL_StatusTypeDef HAL_RNG_Init(RNG_HandleTypeDef *hrng);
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
