---
tags: [reference, function, hal, module-rng]
status: stub
gen: ae9b83bf8c3a
---
# HAL_RNG_MspInit

**Initializes the RNG MSP.**

```c
void HAL_RNG_MspInit(RNG_HandleTypeDef *hrng);
```

## Parameters
- `hrng`: pointer to a RNG_HandleTypeDef structure that contains the configuration information for RNG.

## Returns
None

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
