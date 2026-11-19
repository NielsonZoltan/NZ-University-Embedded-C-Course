---
tags: [reference, index, hal, module-qspi]
status: stub
gen: 254361b7784c
---
# HAL QSPI Driver

ST's high-level **HAL** driver for QSPI. Source files: `stm32l4xx_hal_qspi*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_QSPI_Abort]] | Abort the current transmission. |
| [[HAL_QSPI_AbortCpltCallback]] | Abort completed callback. |
| [[HAL_QSPI_Abort_IT]] | Abort the current transmission (non-blocking function) |
| [[HAL_QSPI_AutoPolling]] | Configure the QSPI Automatic Polling Mode in blocking mode. |
| [[HAL_QSPI_AutoPolling_IT]] | Configure the QSPI Automatic Polling Mode in non-blocking mode. |
| [[HAL_QSPI_CmdCpltCallback]] | Command completed callback. |
| [[HAL_QSPI_Command]] | Set the command configuration. |
| [[HAL_QSPI_Command_IT]] | Set the command configuration in interrupt mode. |
| [[HAL_QSPI_DeInit]] | De-Initialize the QSPI peripheral. |
| [[HAL_QSPI_ErrorCallback]] | Transfer Error callback. |
| [[HAL_QSPI_FifoThresholdCallback]] | FIFO Threshold callback. |
| [[HAL_QSPI_GetError]] | Return the QSPI error code. |
| [[HAL_QSPI_GetFifoThreshold]] | Get QSPI Fifo threshold. |
| [[HAL_QSPI_GetState]] | Return the QSPI handle state. |
| [[HAL_QSPI_IRQHandler]] | Handle QSPI interrupt request. |
| [[HAL_QSPI_Init]] | Initialize the QSPI mode according to the specified parameters in the QSPI_InitTypeDef and initialize the associated handle. |
| [[HAL_QSPI_MemoryMapped]] | Configure the Memory Mapped mode. |
| [[HAL_QSPI_MspDeInit]] | DeInitialize the QSPI MSP. |
| [[HAL_QSPI_MspInit]] | Initialize the QSPI MSP. |
| [[HAL_QSPI_Receive]] | Receive an amount of data in blocking mode. |
| [[HAL_QSPI_Receive_DMA]] | Receive an amount of data in non-blocking mode with DMA. |
| [[HAL_QSPI_Receive_IT]] | Receive an amount of data in non-blocking mode with interrupt. |
| [[HAL_QSPI_RegisterCallback]] | Register a User QSPI Callback To be used to override the weak predefined callback |
| [[HAL_QSPI_RxCpltCallback]] | Rx Transfer completed callback. |
| [[HAL_QSPI_RxHalfCpltCallback]] | Rx Half Transfer completed callback. |
| [[HAL_QSPI_SetFifoThreshold]] | Set QSPI Fifo threshold. |
| [[HAL_QSPI_SetFlashID]] | Set FlashID. |
| [[HAL_QSPI_SetTimeout]] | Set QSPI timeout. |
| [[HAL_QSPI_StatusMatchCallback]] | Status Match callback. |
| [[HAL_QSPI_TimeOutCallback]] | Timeout callback. |
| [[HAL_QSPI_Transmit]] | Transmit an amount of data in blocking mode. |
| [[HAL_QSPI_Transmit_DMA]] | Send an amount of data in non-blocking mode with DMA. |
| [[HAL_QSPI_Transmit_IT]] | Send an amount of data in non-blocking mode with interrupt. |
| [[HAL_QSPI_TxCpltCallback]] | Tx Transfer completed callback. |
| [[HAL_QSPI_TxHalfCpltCallback]] | Tx Half Transfer completed callback. |
| [[HAL_QSPI_UnRegisterCallback]] | Unregister a User QSPI Callback QSPI Callback is redirected to the weak predefined callback |

## Related
- [[Quad-SPI]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
