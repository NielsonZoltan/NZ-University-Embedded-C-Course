---
tags: [reference, function, hal, module-comp]
status: stub
gen: f9000286746a
---
# HAL_COMP_UnRegisterCallback

**Unregister a COMP Callback COMP callback is redirected to the weak predefined callback**

```c
HAL_StatusTypeDef HAL_COMP_UnRegisterCallback(COMP_HandleTypeDef *hcomp, HAL_COMP_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hcomp`: Pointer to a COMP_HandleTypeDef structure that contains the configuration information for the specified COMP.
- `CallbackID`: ID of the callback to be unregistered This parameter can be one of the following values: HAL_COMP_TRIGGER_CB_ID Trigger callback ID HAL_COMP_MSPINIT_CB_ID MspInit callback ID HAL_COMP_MSPDEINIT_CB_ID MspDeInit callback ID

## Returns
HAL status

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
