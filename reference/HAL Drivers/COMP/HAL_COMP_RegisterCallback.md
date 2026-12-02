---
tags: [reference, function, hal, module-comp]
status: stub
gen: 7f4071eb6cc5
---
# HAL_COMP_RegisterCallback

**Register a User COMP Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_COMP_RegisterCallback(COMP_HandleTypeDef *hcomp, HAL_COMP_CallbackIDTypeDef CallbackID, pCOMP_CallbackTypeDef pCallback);
```

## Parameters
- `hcomp`: Pointer to a COMP_HandleTypeDef structure that contains the configuration information for the specified COMP.
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_COMP_TRIGGER_CB_ID Trigger callback ID HAL_COMP_MSPINIT_CB_ID MspInit callback ID HAL_COMP_MSPDEINIT_CB_ID MspDeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
