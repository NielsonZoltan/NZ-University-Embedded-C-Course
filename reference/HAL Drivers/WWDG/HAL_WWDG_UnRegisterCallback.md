---
tags: [reference, function, hal, module-wwdg]
status: stub
gen: 69703981addf
---
# HAL_WWDG_UnRegisterCallback

**Unregister a WWDG Callback WWDG Callback is redirected to the weak (surcharged) predefined callback**

```c
HAL_StatusTypeDef HAL_WWDG_UnRegisterCallback(WWDG_HandleTypeDef *hwwdg, HAL_WWDG_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hwwdg`: WWDG handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_WWDG_EWI_CB_ID Early WakeUp Interrupt Callback ID HAL_WWDG_MSPINIT_CB_ID MspInit callback ID

## Returns
status

## Related
- [[HAL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_wwdg.c`
