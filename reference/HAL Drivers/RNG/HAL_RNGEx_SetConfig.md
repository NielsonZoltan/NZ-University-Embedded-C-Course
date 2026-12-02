---
tags: [reference, function, hal, module-rng]
status: stub
gen: 1f13afe33b86
---
# HAL_RNGEx_SetConfig

**Configure the RNG with the specified parameters in the RNG_ConfigTypeDef.**

```c
HAL_StatusTypeDef HAL_RNGEx_SetConfig(RNG_HandleTypeDef *hrng, const RNG_ConfigTypeDef *pConf);
```

## Parameters
- `hrng`: pointer to a RNG_HandleTypeDef structure that contains the configuration information for RNG.
- `pConf`: pointer to a RNG_ConfigTypeDef structure that contains the configuration information for RNG module

## Returns
HAL status

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng_ex.c`
