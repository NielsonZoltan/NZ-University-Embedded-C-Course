---
tags: [reference, function, hal, module-opamp]
status: stub
gen: 141dafb547f5
---
# HAL_OPAMP_RegisterCallback

**Register a User OPAMP Callback To be used instead of the weak (overridden) predefined callback**

```c
HAL_StatusTypeDef HAL_OPAMP_RegisterCallback (OPAMP_HandleTypeDef *hopamp, HAL_OPAMP_CallbackIDTypeDef CallbackID, pOPAMP_CallbackTypeDef pCallback);
```

## Parameters
- `hopamp`: : OPAMP handle
- `CallbackID`: : ID of the callback to be registered This parameter can be one of the following values: HAL_OPAMP_MSPINIT_CB_ID OPAMP MspInit callback ID HAL_OPAMP_MSPDEINIT_CB_ID OPAMP MspDeInit callback ID
- `pCallback`: : pointer to the Callback function

## Returns
status

## Related
- [[HAL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_opamp.c`
