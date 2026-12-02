---
tags: [reference, index, hal, module-uart]
status: stub
gen: 77501832e69e
---
# HAL UART Driver

ST's high-level **HAL** driver for UART. Source files: `stm32l4xx_hal_uart*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_HalfDuplex_EnableReceiver]] | Enable the UART receiver and disable the UART transmitter. |
| [[HAL_HalfDuplex_EnableTransmitter]] | Enable the UART transmitter and disable the UART receiver. |
| [[HAL_HalfDuplex_Init]] | Initialize the half-duplex mode according to the specified parameters in the UART_InitTypeDef and creates the associated handle. |
| [[HAL_LIN_Init]] | Initialize the LIN mode according to the specified parameters in the UART_InitTypeDef and creates the associated handle. |
| [[HAL_LIN_SendBreak]] | Transmit break characters. |
| [[HAL_MultiProcessorEx_AddressLength_Set]] | By default in multiprocessor mode, when the wake up method is set to address mark, the UART handles only 4-bit long addresses detection; this API allows to enable longer addresses detection (6-, 7- or 8-bit long). |
| [[HAL_MultiProcessor_DisableMuteMode]] | Disable UART mute mode (does not mean the UART actually exits mute mode as it may not have been in mute mode at this very moment). |
| [[HAL_MultiProcessor_EnableMuteMode]] | Enable UART in mute mode (does not mean UART enters mute mode; to enter mute mode, HAL_MultiProcessor_EnterMuteMode() API must be called). |
| [[HAL_MultiProcessor_EnterMuteMode]] | Enter UART mute mode (means UART actually enters mute mode). |
| [[HAL_MultiProcessor_Init]] | Initialize the multiprocessor mode according to the specified parameters in the UART_InitTypeDef and initialize the associated handle. |
| [[HAL_RS485Ex_Init]] | Initialize the RS485 Driver enable feature according to the specified parameters in the UART_InitTypeDef and creates the associated handle. |
| [[HAL_UARTEx_DisableClockStopMode]] | Disable UART Clock when in Stop Mode. |
| [[HAL_UARTEx_DisableFifoMode]] | Disable the FIFO mode. |
| [[HAL_UARTEx_DisableStopMode]] | Disable UART Stop Mode. |
| [[HAL_UARTEx_EnableClockStopMode]] | Keep UART Clock enabled when in Stop Mode. |
| [[HAL_UARTEx_EnableFifoMode]] | Enable the FIFO mode. |
| [[HAL_UARTEx_EnableStopMode]] | Enable UART Stop Mode. |
| [[HAL_UARTEx_GetRxEventType]] | Provide Rx Event type that has lead to RxEvent callback execution. |
| [[HAL_UARTEx_ReceiveToIdle]] | Receive an amount of data in blocking mode till either the expected number of data is received or an IDLE event occurs. |
| [[HAL_UARTEx_ReceiveToIdle_DMA]] | Receive an amount of data in DMA mode till either the expected number of data is received or an IDLE event occurs. |
| [[HAL_UARTEx_ReceiveToIdle_IT]] | Receive an amount of data in interrupt mode till either the expected number of data is received or an IDLE event occurs. |
| [[HAL_UARTEx_RxEventCallback]] | Reception Event Callback (Rx event notification called after use of advanced reception service). |
| [[HAL_UARTEx_RxFifoFullCallback]] | UART RX Fifo full callback. |
| [[HAL_UARTEx_SetRxFifoThreshold]] | Set the RXFIFO threshold. |
| [[HAL_UARTEx_SetTxFifoThreshold]] | Set the TXFIFO threshold. |
| [[HAL_UARTEx_StopModeWakeUpSourceConfig]] | Set Wakeup from Stop mode interrupt flag selection. |
| [[HAL_UARTEx_TxFifoEmptyCallback]] | UART TX Fifo empty callback. |
| [[HAL_UARTEx_WakeupCallback]] | UART wakeup from Stop mode callback. |
| [[HAL_UART_Abort]] | Abort ongoing transfers (blocking mode). |
| [[HAL_UART_AbortCpltCallback]] | UART Abort Complete callback. |
| [[HAL_UART_AbortReceive]] | Abort ongoing Receive transfer (blocking mode). |
| [[HAL_UART_AbortReceiveCpltCallback]] | UART Abort Receive Complete callback. |
| [[HAL_UART_AbortReceive_IT]] | Abort ongoing Receive transfer (Interrupt mode). |
| [[HAL_UART_AbortTransmit]] | Abort ongoing Transmit transfer (blocking mode). |
| [[HAL_UART_AbortTransmitCpltCallback]] | UART Abort Complete callback. |
| [[HAL_UART_AbortTransmit_IT]] | Abort ongoing Transmit transfer (Interrupt mode). |
| [[HAL_UART_Abort_IT]] | Abort ongoing transfers (Interrupt mode). |
| [[HAL_UART_DMAPause]] | Pause the DMA Transfer. |
| [[HAL_UART_DMAResume]] | Resume the DMA Transfer. |
| [[HAL_UART_DMAStop]] | Stop the DMA Transfer. |
| [[HAL_UART_DeInit]] | DeInitialize the UART peripheral. |
| [[HAL_UART_DisableReceiverTimeout]] | Disable the UART receiver timeout feature. |
| [[HAL_UART_EnableReceiverTimeout]] | Enable the UART receiver timeout feature. |
| [[HAL_UART_ErrorCallback]] | UART error callback. |
| [[HAL_UART_GetError]] | Return the UART handle error code. |
| [[HAL_UART_GetState]] | Return the UART handle state. |
| [[HAL_UART_IRQHandler]] | Handle UART interrupt request. |
| [[HAL_UART_Init]] | Initialize the UART mode according to the specified parameters in the UART_InitTypeDef and initialize the associated handle. |
| [[HAL_UART_MspDeInit]] | DeInitialize the UART MSP. |
| [[HAL_UART_MspInit]] | Initialize the UART MSP. |
| [[HAL_UART_Receive]] | Receive an amount of data in blocking mode. |
| [[HAL_UART_Receive_DMA]] | Receive an amount of data in DMA mode. |
| [[HAL_UART_Receive_IT]] | Receive an amount of data in interrupt mode. |
| [[HAL_UART_ReceiverTimeout_Config]] | Update on the fly the receiver timeout value in RTOR register. |
| [[HAL_UART_RegisterCallback]] | Register a User UART Callback To be used to override the weak predefined callback |
| [[HAL_UART_RegisterRxEventCallback]] | Register a User UART Rx Event Callback To be used instead of the weak predefined callback |
| [[HAL_UART_RxCpltCallback]] | Rx Transfer completed callback. |
| [[HAL_UART_RxHalfCpltCallback]] | Rx Half Transfer completed callback. |
| [[HAL_UART_Transmit]] | Send an amount of data in blocking mode. |
| [[HAL_UART_Transmit_DMA]] | Send an amount of data in DMA mode. |
| [[HAL_UART_Transmit_IT]] | Send an amount of data in interrupt mode. |
| [[HAL_UART_TxCpltCallback]] | Tx Transfer completed callback. |
| [[HAL_UART_TxHalfCpltCallback]] | Tx Half Transfer completed callback. |
| [[HAL_UART_UnRegisterCallback]] | Unregister an UART Callback UART callaback is redirected to the weak predefined callback |
| [[HAL_UART_UnRegisterRxEventCallback]] | UnRegister the UART Rx Event Callback UART Rx Event Callback is redirected to the weak HAL_UARTEx_RxEventCallback() predefined callback |

## Related
- [[UART]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
