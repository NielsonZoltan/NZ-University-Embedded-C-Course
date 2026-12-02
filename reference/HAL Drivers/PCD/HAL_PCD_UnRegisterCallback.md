---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 974b71f966ab
---
# HAL_PCD_UnRegisterCallback

**Unregister an USB PCD Callback USB PCD callback is redirected to the weak predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_UnRegisterCallback(PCD_HandleTypeDef *hpcd, HAL_PCD_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hpcd`: USB PCD handle
- `CallbackID`: ID of the callback to be unregistered This parameter can be one of the following values: HAL_PCD_SOF_CB_ID USB PCD SOF callback ID HAL_PCD_SETUPSTAGE_CB_ID USB PCD Setup callback ID HAL_PCD_RESET_CB_ID USB PCD Reset callback ID HAL_PCD_SUSPEND_CB_ID USB PCD Suspend callback ID HAL_PCD_RESUME_CB_ID USB PCD Resume callback ID HAL_PCD_CONNECT_CB_ID USB PCD Connect callback ID HAL_PCD_DISCONNECT_CB_ID USB PCD Disconnect callback ID HAL_PCD_MSPINIT_CB_ID MspDeInit callback ID HAL_PCD_MSPDEINIT_CB_ID MspDeInit callback ID

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
