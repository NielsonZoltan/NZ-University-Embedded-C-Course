---
tags: [reference, function, hal, module-rng]
status: stub
gen: b3690a5f8539
---
# HAL_RNG_RegisterCallback

**Register a User RNG Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_RNG_RegisterCallback(RNG_HandleTypeDef *hrng, HAL_RNG_CallbackIDTypeDef CallbackID, pRNG_CallbackTypeDef pCallback);
```

## Parameters
- `hrng`: RNG handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_RNG_ERROR_CB_ID Error callback ID HAL_RNG_MSPINIT_CB_ID MspInit callback ID HAL_RNG_MSPDEINIT_CB_ID MspDeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
