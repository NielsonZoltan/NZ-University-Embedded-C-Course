---
tags: [reference, function, hal, module-rng]
status: stub
gen: 27e8f9c78d04
---
# HAL_RNG_RegisterReadyDataCallback

**Register Data Ready RNG Callback To be used instead of the weak HAL_RNG_ReadyDataCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_RNG_RegisterReadyDataCallback(RNG_HandleTypeDef *hrng, pRNG_ReadyDataCallbackTypeDef pCallback);
```

## Parameters
- `hrng`: RNG handle
- `pCallback`: pointer to the Data Ready Callback function

## Returns
HAL status

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
