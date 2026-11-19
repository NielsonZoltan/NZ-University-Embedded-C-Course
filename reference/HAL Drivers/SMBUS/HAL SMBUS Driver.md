---
tags: [reference, index, hal, module-smbus]
status: stub
gen: 9c49ef5461a5
---
# HAL SMBUS Driver

ST's high-level **HAL** driver for SMBUS. Source files: `stm32l4xx_hal_smbus*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_SMBUSEx_DisableFastModePlus]] | Disable the SMBUS fast mode plus driving capability. |
| [[HAL_SMBUSEx_DisableWakeUp]] | Disable SMBUS wakeup from Stop mode(s). |
| [[HAL_SMBUSEx_EnableFastModePlus]] | Enable the SMBUS fast mode plus driving capability. |
| [[HAL_SMBUSEx_EnableWakeUp]] | Enable SMBUS wakeup from Stop mode(s). |
| [[HAL_SMBUS_AddrCallback]] | Slave Address Match callback. |
| [[HAL_SMBUS_ConfigAnalogFilter]] | Configure Analog noise filter. |
| [[HAL_SMBUS_ConfigDigitalFilter]] | Configure Digital noise filter. |
| [[HAL_SMBUS_DeInit]] | DeInitialize the SMBUS peripheral. |
| [[HAL_SMBUS_DisableAlert_IT]] | Disable the SMBUS alert mode with Interrupt. |
| [[HAL_SMBUS_DisableListen_IT]] | Disable the Address listen mode with Interrupt. |
| [[HAL_SMBUS_ER_IRQHandler]] | Handle SMBUS error interrupt request. |
| [[HAL_SMBUS_EV_IRQHandler]] | Handle SMBUS event interrupt request. |
| [[HAL_SMBUS_EnableAlert_IT]] | Enable the SMBUS alert mode with Interrupt. |
| [[HAL_SMBUS_EnableListen_IT]] | Enable the Address listen mode with Interrupt. |
| [[HAL_SMBUS_ErrorCallback]] | SMBUS error callback. |
| [[HAL_SMBUS_GetError]] | Return the SMBUS error code. |
| [[HAL_SMBUS_GetState]] | Return the SMBUS handle state. |
| [[HAL_SMBUS_Init]] | Initialize the SMBUS according to the specified parameters in the SMBUS_InitTypeDef and initialize the associated handle. |
| [[HAL_SMBUS_IsDeviceReady]] | Check if target device is ready for communication. |
| [[HAL_SMBUS_ListenCpltCallback]] | Listen Complete callback. |
| [[HAL_SMBUS_MasterRxCpltCallback]] | Master Rx Transfer completed callback. |
| [[HAL_SMBUS_MasterTxCpltCallback]] | Master Tx Transfer completed callback. |
| [[HAL_SMBUS_Master_Abort_IT]] | Abort a master/host SMBUS process communication with Interrupt. |
| [[HAL_SMBUS_Master_Receive_IT]] | Receive in master/host SMBUS mode an amount of data in non-blocking mode with Interrupt. |
| [[HAL_SMBUS_Master_Transmit_IT]] | Transmit in master/host SMBUS mode an amount of data in non-blocking mode with Interrupt. |
| [[HAL_SMBUS_MspDeInit]] | DeInitialize the SMBUS MSP. |
| [[HAL_SMBUS_MspInit]] | Initialize the SMBUS MSP. |
| [[HAL_SMBUS_RegisterAddrCallback]] | Register the Slave Address Match SMBUS Callback To be used instead of the weak HAL_SMBUS_AddrCallback() predefined callback |
| [[HAL_SMBUS_RegisterCallback]] | Register a User SMBUS Callback To be used instead of the weak predefined callback |
| [[HAL_SMBUS_SlaveRxCpltCallback]] | Slave Rx Transfer completed callback. |
| [[HAL_SMBUS_SlaveTxCpltCallback]] | Slave Tx Transfer completed callback. |
| [[HAL_SMBUS_Slave_Receive_IT]] | Receive in slave/device SMBUS mode an amount of data in non-blocking mode with Interrupt. |
| [[HAL_SMBUS_Slave_Transmit_IT]] | Transmit in slave/device SMBUS mode an amount of data in non-blocking mode with Interrupt. |
| [[HAL_SMBUS_UnRegisterAddrCallback]] | UnRegister the Slave Address Match SMBUS Callback Info Ready SMBUS Callback is redirected to the weak HAL_SMBUS_AddrCallback() predefined callback |
| [[HAL_SMBUS_UnRegisterCallback]] | Unregister an SMBUS Callback SMBUS callback is redirected to the weak predefined callback |

## Related
- [[SMBus]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
