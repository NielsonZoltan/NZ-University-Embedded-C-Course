---
tags: [reference, index, hal, module-pcd]
status: stub
gen: 656387cd0a7a
---
# HAL PCD Driver

ST's high-level **HAL** driver for PCD. Source files: `stm32l4xx_hal_pcd*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_PCDEx_ActivateBCD]] | Activate BatteryCharging feature. |
| [[HAL_PCDEx_ActivateLPM]] | Activate LPM feature. |
| [[HAL_PCDEx_BCD_Callback]] | Send BatteryCharging message to user layer callback. |
| [[HAL_PCDEx_BCD_VBUSDetect]] | Handle BatteryCharging Process. |
| [[HAL_PCDEx_DeActivateBCD]] | Deactivate BatteryCharging feature. |
| [[HAL_PCDEx_DeActivateLPM]] | Deactivate LPM feature. |
| [[HAL_PCDEx_LPM_Callback]] | Send LPM message to user layer callback. |
| [[HAL_PCDEx_PMAConfig]] | Configure PMA for EP |
| [[HAL_PCDEx_SetRxFiFo]] | Set Rx FIFO |
| [[HAL_PCDEx_SetTxFiFo]] | Set Tx FIFO |
| [[HAL_PCD_ActivateRemoteWakeup]] | Activate remote wakeup signalling |
| [[HAL_PCD_ConnectCallback]] | Connection event callback. |
| [[HAL_PCD_DataInStageCallback]] | Data IN stage callback |
| [[HAL_PCD_DataOutStageCallback]] | Data OUT stage callback. |
| [[HAL_PCD_DeActivateRemoteWakeup]] | De-activate remote wakeup signalling. |
| [[HAL_PCD_DeInit]] | DeInitializes the PCD peripheral. |
| [[HAL_PCD_DevConnect]] | Connect the USB device |
| [[HAL_PCD_DevDisconnect]] | Disconnect the USB device. |
| [[HAL_PCD_DisconnectCallback]] | Disconnection event callback. |
| [[HAL_PCD_EP_Abort]] | Abort an USB EP transaction. |
| [[HAL_PCD_EP_Close]] | Deactivate an endpoint. |
| [[HAL_PCD_EP_ClrStall]] | Clear a STALL condition over in an endpoint |
| [[HAL_PCD_EP_DB_Receive]] | Manage double buffer bulk out transaction from ISR |
| [[HAL_PCD_EP_DB_Transmit]] | Manage double buffer bulk IN transaction from ISR |
| [[HAL_PCD_EP_Flush]] | Flush an endpoint |
| [[HAL_PCD_EP_GetRxCount]] | Get Received Data Size |
| [[HAL_PCD_EP_Open]] | Open and configure an endpoint. |
| [[HAL_PCD_EP_Receive]] | Receive an amount of data. |
| [[HAL_PCD_EP_SetStall]] | Set a STALL condition over an endpoint |
| [[HAL_PCD_EP_Transmit]] | Send an amount of data |
| [[HAL_PCD_GetState]] | Return the PCD handle state. |
| [[HAL_PCD_IRQHandler]] | Handles PCD interrupt request. |
| [[HAL_PCD_ISOINIncompleteCallback]] | Incomplete ISO IN callback. |
| [[HAL_PCD_ISOOUTIncompleteCallback]] | Incomplete ISO OUT callback. |
| [[HAL_PCD_Init]] | Initializes the PCD according to the specified parameters in the PCD_InitTypeDef and initialize the associated handle. |
| [[HAL_PCD_MspDeInit]] | DeInitializes PCD MSP. |
| [[HAL_PCD_MspInit]] | Initializes the PCD MSP. |
| [[HAL_PCD_RegisterBcdCallback]] | Register USB PCD BCD Callback To be used instead of the weak HAL_PCDEx_BCD_Callback() predefined callback |
| [[HAL_PCD_RegisterCallback]] | Register a User USB PCD Callback To be used instead of the weak predefined callback |
| [[HAL_PCD_RegisterDataInStageCallback]] | Register USB PCD Data IN Stage Callback To be used instead of the weak HAL_PCD_DataInStageCallback() predefined callback |
| [[HAL_PCD_RegisterDataOutStageCallback]] | Register USB PCD Data OUT Stage Callback To be used instead of the weak HAL_PCD_DataOutStageCallback() predefined callback |
| [[HAL_PCD_RegisterIsoInIncpltCallback]] | Register USB PCD Iso IN incomplete Callback To be used instead of the weak HAL_PCD_ISOINIncompleteCallback() predefined callback |
| [[HAL_PCD_RegisterIsoOutIncpltCallback]] | Register USB PCD Iso OUT incomplete Callback To be used instead of the weak HAL_PCD_ISOOUTIncompleteCallback() predefined callback |
| [[HAL_PCD_RegisterLpmCallback]] | Register USB PCD LPM Callback To be used instead of the weak HAL_PCDEx_LPM_Callback() predefined callback |
| [[HAL_PCD_ResetCallback]] | USB Reset callback. |
| [[HAL_PCD_ResumeCallback]] | Resume event callback. |
| [[HAL_PCD_SOFCallback]] | USB Start Of Frame callback. |
| [[HAL_PCD_SetAddress]] | Set the USB Device address. |
| [[HAL_PCD_SetupStageCallback]] | Setup stage callback |
| [[HAL_PCD_Start]] | Start the USB device |
| [[HAL_PCD_Stop]] | Stop the USB device. |
| [[HAL_PCD_SuspendCallback]] | Suspend event callback. |
| [[HAL_PCD_UnRegisterBcdCallback]] | Unregister the USB PCD BCD Callback USB BCD Callback is redirected to the weak HAL_PCDEx_BCD_Callback() predefined callback |
| [[HAL_PCD_UnRegisterCallback]] | Unregister an USB PCD Callback USB PCD callback is redirected to the weak predefined callback |
| [[HAL_PCD_UnRegisterDataInStageCallback]] | Unregister the USB PCD Data IN Stage Callback USB PCD Data OUT Stage Callback is redirected to the weak HAL_PCD_DataInStageCallback() predefined callback |
| [[HAL_PCD_UnRegisterDataOutStageCallback]] | Unregister the USB PCD Data OUT Stage Callback USB PCD Data OUT Stage Callback is redirected to the weak HAL_PCD_DataOutStageCallback() predefined callback |
| [[HAL_PCD_UnRegisterIsoInIncpltCallback]] | Unregister the USB PCD Iso IN incomplete Callback USB PCD Iso IN incomplete Callback is redirected to the weak HAL_PCD_ISOINIncompleteCallback() predefined callback |
| [[HAL_PCD_UnRegisterIsoOutIncpltCallback]] | Unregister the USB PCD Iso OUT incomplete Callback USB PCD Iso OUT incomplete Callback is redirected to the weak HAL_PCD_ISOOUTIncompleteCallback() predefined callback |
| [[HAL_PCD_UnRegisterLpmCallback]] | Unregister the USB PCD LPM Callback USB LPM Callback is redirected to the weak HAL_PCDEx_LPM_Callback() predefined callback |

## Related
- [[USB Device]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
