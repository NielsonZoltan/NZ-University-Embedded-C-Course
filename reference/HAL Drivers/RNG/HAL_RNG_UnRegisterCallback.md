---
tags: [reference, function, hal, module-rng]
status: stub
gen: 7a85e02e434e
---
# HAL_RNG_UnRegisterCallback

**Unregister an RNG Callback RNG callback is redirected to the weak predefined callback**

```c
HAL_StatusTypeDef HAL_RNG_UnRegisterCallback(RNG_HandleTypeDef *hrng, HAL_RNG_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hrng`: RNG handle
- `CallbackID`: ID of the callback to be unregistered This parameter can be one of the following values: HAL_RNG_ERROR_CB_ID Error callback ID HAL_RNG_MSPINIT_CB_ID MspInit callback ID HAL_RNG_MSPDEINIT_CB_ID MspDeInit callback ID

## Returns
HAL status

## Related
- [[HAL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rng.c`
