---
tags: [reference, function, hal, module-rng]
status: stub
gen: 5e0a8d3bae39
---
# HAL_RNG_GetError

**Return the RNG handle error code.**

```c
uint32_t HAL_RNG_GetError(const RNG_HandleTypeDef *hrng);
```

## Parameters
- `hrng`: : pointer to a RNG_HandleTypeDef structure.

## Returns
RNG Error Code

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
