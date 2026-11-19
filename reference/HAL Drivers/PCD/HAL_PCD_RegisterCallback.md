---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 1898a13c001b
---
# HAL_PCD_RegisterCallback

**Register a User USB PCD Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_RegisterCallback(PCD_HandleTypeDef *hpcd, HAL_PCD_CallbackIDTypeDef CallbackID, pPCD_CallbackTypeDef pCallback);
```

## Parameters
- `hpcd`: USB PCD handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_PCD_SOF_CB_ID USB PCD SOF callback ID HAL_PCD_SETUPSTAGE_CB_ID USB PCD Setup callback ID HAL_PCD_RESET_CB_ID USB PCD Reset callback ID HAL_PCD_SUSPEND_CB_ID USB PCD Suspend callback ID HAL_PCD_RESUME_CB_ID USB PCD Resume callback ID HAL_PCD_CONNECT_CB_ID USB PCD Connect callback ID HAL_PCD_DISCONNECT_CB_ID USB PCD Disconnect callback ID HAL_PCD_MSPINIT_CB_ID MspDeInit callback ID HAL_PCD_MSPDEINIT_CB_ID MspDeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
