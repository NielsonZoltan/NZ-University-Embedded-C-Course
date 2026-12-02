---
tags: [reference, function, hal, module-opamp]
status: stub
gen: 22241394e2a4
---
# HAL_OPAMP_UnRegisterCallback

**Unregister a User OPAMP Callback OPAMP Callback is redirected to the weak (overridden) predefined callback**

```c
HAL_StatusTypeDef HAL_OPAMP_UnRegisterCallback (OPAMP_HandleTypeDef *hopamp, HAL_OPAMP_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hopamp`: : OPAMP handle
- `CallbackID`: : ID of the callback to be unregistered This parameter can be one of the following values: HAL_OPAMP_MSPINIT_CB_ID OPAMP MSP Init Callback ID HAL_OPAMP_MSPDEINIT_CB_ID OPAMP MSP DeInit Callback ID HAL_OPAMP_ALL_CB_ID OPAMP All Callbacks

## Returns
status

## Related
- [[HAL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_opamp.c`
