---
tags: [reference, function, hal, module-tsc]
status: stub
gen: b817932d6e41
---
# HAL_TSC_RegisterCallback

**Register a User TSC Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_TSC_RegisterCallback(TSC_HandleTypeDef *htsc, HAL_TSC_CallbackIDTypeDef CallbackID, pTSC_CallbackTypeDef pCallback);
```

## Parameters
- `htsc`: Pointer to a TSC_HandleTypeDef structure that contains the configuration information for the specified TSC.
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_TSC_CONV_COMPLETE_CB_ID Conversion completed callback ID HAL_TSC_ERROR_CB_ID Error callback ID HAL_TSC_MSPINIT_CB_ID MspInit callback ID HAL_TSC_MSPDEINIT_CB_ID MspDeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Related
- [[HAL TSC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tsc.c`
