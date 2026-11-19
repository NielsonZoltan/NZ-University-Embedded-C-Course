---
tags: [reference, index, hal, module-i2c]
status: stub
gen: 20da3dee0eb3
---
# HAL I2C Driver

ST's high-level **HAL** driver for I2C. Source files: `stm32l4xx_hal_i2c*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_I2CEx_ConfigAnalogFilter]] | Configure I2C Analog noise filter. |
| [[HAL_I2CEx_ConfigDigitalFilter]] | Configure I2C Digital noise filter. |
| [[HAL_I2CEx_DisableFastModePlus]] | Disable the I2C fast mode plus driving capability. |
| [[HAL_I2CEx_DisableWakeUp]] | Disable I2C wakeup from Stop mode(s). |
| [[HAL_I2CEx_EnableFastModePlus]] | Enable the I2C fast mode plus driving capability. |
| [[HAL_I2CEx_EnableWakeUp]] | Enable I2C wakeup from Stop mode(s). |
| [[HAL_I2C_AbortCpltCallback]] | I2C abort callback. |
| [[HAL_I2C_AddrCallback]] | Slave Address Match callback. |
| [[HAL_I2C_DeInit]] | DeInitialize the I2C peripheral. |
| [[HAL_I2C_DisableListen_IT]] | Disable the Address listen mode with Interrupt. |
| [[HAL_I2C_ER_IRQHandler]] | This function handles I2C error interrupt request. |
| [[HAL_I2C_EV_IRQHandler]] | This function handles I2C event interrupt request. |
| [[HAL_I2C_EnableListen_IT]] | Enable the Address listen mode with Interrupt. |
| [[HAL_I2C_ErrorCallback]] | I2C error callback. |
| [[HAL_I2C_GetError]] | Return the I2C error code. |
| [[HAL_I2C_GetMode]] | Returns the I2C Master, Slave, Memory or no mode. |
| [[HAL_I2C_GetState]] | Return the I2C handle state. |
| [[HAL_I2C_Init]] | Initializes the I2C according to the specified parameters in the I2C_InitTypeDef and initialize the associated handle. |
| [[HAL_I2C_IsDeviceReady]] | Checks if target device is ready for communication. |
| [[HAL_I2C_ListenCpltCallback]] | Listen Complete callback. |
| [[HAL_I2C_MasterRxCpltCallback]] | Master Rx Transfer completed callback. |
| [[HAL_I2C_MasterTxCpltCallback]] | Master Tx Transfer completed callback. |
| [[HAL_I2C_Master_Abort_IT]] | Abort a master or memory I2C IT or DMA process communication with Interrupt. |
| [[HAL_I2C_Master_Receive]] | Receives in master mode an amount of data in blocking mode. |
| [[HAL_I2C_Master_Receive_DMA]] | Receive in master mode an amount of data in non-blocking mode with DMA |
| [[HAL_I2C_Master_Receive_IT]] | Receive in master mode an amount of data in non-blocking mode with Interrupt |
| [[HAL_I2C_Master_Seq_Receive_DMA]] | Sequential receive in master I2C mode an amount of data in non-blocking mode with DMA |
| [[HAL_I2C_Master_Seq_Receive_IT]] | Sequential receive in master I2C mode an amount of data in non-blocking mode with Interrupt |
| [[HAL_I2C_Master_Seq_Transmit_DMA]] | Sequential transmit in master I2C mode an amount of data in non-blocking mode with DMA. |
| [[HAL_I2C_Master_Seq_Transmit_IT]] | Sequential transmit in master I2C mode an amount of data in non-blocking mode with Interrupt. |
| [[HAL_I2C_Master_Transmit]] | Transmits in master mode an amount of data in blocking mode. |
| [[HAL_I2C_Master_Transmit_DMA]] | Transmit in master mode an amount of data in non-blocking mode with DMA |
| [[HAL_I2C_Master_Transmit_IT]] | Transmit in master mode an amount of data in non-blocking mode with Interrupt |
| [[HAL_I2C_MemRxCpltCallback]] | Memory Rx Transfer completed callback. |
| [[HAL_I2C_MemTxCpltCallback]] | Memory Tx Transfer completed callback. |
| [[HAL_I2C_Mem_Read]] | Read an amount of data in blocking mode from a specific memory address |
| [[HAL_I2C_Mem_Read_DMA]] | Reads an amount of data in non-blocking mode with DMA from a specific memory address. |
| [[HAL_I2C_Mem_Read_IT]] | Read an amount of data in non-blocking mode with Interrupt from a specific memory address |
| [[HAL_I2C_Mem_Write]] | Write an amount of data in blocking mode to a specific memory address |
| [[HAL_I2C_Mem_Write_DMA]] | Write an amount of data in non-blocking mode with DMA to a specific memory address |
| [[HAL_I2C_Mem_Write_IT]] | Write an amount of data in non-blocking mode with Interrupt to a specific memory address |
| [[HAL_I2C_MspDeInit]] | DeInitialize the I2C MSP. |
| [[HAL_I2C_MspInit]] | Initialize the I2C MSP. |
| [[HAL_I2C_RegisterAddrCallback]] | Register the Slave Address Match I2C Callback To be used instead of the weak HAL_I2C_AddrCallback() predefined callback |
| [[HAL_I2C_RegisterCallback]] | Register a User I2C Callback To be used instead of the weak predefined callback |
| [[HAL_I2C_SlaveRxCpltCallback]] | Slave Rx Transfer completed callback. |
| [[HAL_I2C_SlaveTxCpltCallback]] | Slave Tx Transfer completed callback. |
| [[HAL_I2C_Slave_Receive]] | Receive in slave mode an amount of data in blocking mode |
| [[HAL_I2C_Slave_Receive_DMA]] | Receive in slave mode an amount of data in non-blocking mode with DMA |
| [[HAL_I2C_Slave_Receive_IT]] | Receive in slave mode an amount of data in non-blocking mode with Interrupt |
| [[HAL_I2C_Slave_Seq_Receive_DMA]] | Sequential receive in slave/device I2C mode an amount of data in non-blocking mode with DMA |
| [[HAL_I2C_Slave_Seq_Receive_IT]] | Sequential receive in slave/device I2C mode an amount of data in non-blocking mode with Interrupt |
| [[HAL_I2C_Slave_Seq_Transmit_DMA]] | Sequential transmit in slave/device I2C mode an amount of data in non-blocking mode with DMA |
| [[HAL_I2C_Slave_Seq_Transmit_IT]] | Sequential transmit in slave/device I2C mode an amount of data in non-blocking mode with Interrupt |
| [[HAL_I2C_Slave_Transmit]] | Transmits in slave mode an amount of data in blocking mode. |
| [[HAL_I2C_Slave_Transmit_DMA]] | Transmit in slave mode an amount of data in non-blocking mode with DMA |
| [[HAL_I2C_Slave_Transmit_IT]] | Transmit in slave mode an amount of data in non-blocking mode with Interrupt |
| [[HAL_I2C_UnRegisterAddrCallback]] | UnRegister the Slave Address Match I2C Callback Info Ready I2C Callback is redirected to the weak HAL_I2C_AddrCallback() predefined callback |
| [[HAL_I2C_UnRegisterCallback]] | Unregister an I2C Callback I2C callback is redirected to the weak predefined callback |

## Related
- [[I2C]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
