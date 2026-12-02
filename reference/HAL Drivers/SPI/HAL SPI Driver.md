---
tags: [reference, index, hal, module-spi]
status: stub
gen: 679f4518721d
---
# HAL SPI Driver

ST's high-level **HAL** driver for SPI. Source files: `stm32l4xx_hal_spi*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_SPIEx_FlushRxFifo]] | Flush the RX fifo. |
| [[HAL_SPI_Abort]] | Abort ongoing transfer (blocking mode). |
| [[HAL_SPI_AbortCpltCallback]] | SPI Abort Complete callback. |
| [[HAL_SPI_Abort_IT]] | Abort ongoing transfer (Interrupt mode). |
| [[HAL_SPI_DMAPause]] | Pause the DMA Transfer. |
| [[HAL_SPI_DMAResume]] | Resume the DMA Transfer. |
| [[HAL_SPI_DMAStop]] | Stop the DMA Transfer. |
| [[HAL_SPI_DeInit]] | De-Initialize the SPI peripheral. |
| [[HAL_SPI_ErrorCallback]] | SPI error callback. |
| [[HAL_SPI_GetError]] | Return the SPI error code. |
| [[HAL_SPI_GetState]] | Return the SPI handle state. |
| [[HAL_SPI_IRQHandler]] | Handle SPI interrupt request. |
| [[HAL_SPI_Init]] | Initialize the SPI according to the specified parameters in the SPI_InitTypeDef and initialize the associated handle. |
| [[HAL_SPI_MspDeInit]] | De-Initialize the SPI MSP. |
| [[HAL_SPI_MspInit]] | Initialize the SPI MSP. |
| [[HAL_SPI_Receive]] | Receive an amount of data in blocking mode. |
| [[HAL_SPI_Receive_DMA]] | Receive an amount of data in non-blocking mode with DMA. |
| [[HAL_SPI_Receive_IT]] | Receive an amount of data in non-blocking mode with Interrupt. |
| [[HAL_SPI_RegisterCallback]] | Register a User SPI Callback To be used instead of the weak predefined callback |
| [[HAL_SPI_RxCpltCallback]] | Rx Transfer completed callback. |
| [[HAL_SPI_RxHalfCpltCallback]] | Rx Half Transfer completed callback. |
| [[HAL_SPI_Transmit]] | Transmit an amount of data in blocking mode. |
| [[HAL_SPI_TransmitReceive]] | Transmit and Receive an amount of data in blocking mode. |
| [[HAL_SPI_TransmitReceive_DMA]] | Transmit and Receive an amount of data in non-blocking mode with DMA. |
| [[HAL_SPI_TransmitReceive_IT]] | Transmit and Receive an amount of data in non-blocking mode with Interrupt. |
| [[HAL_SPI_Transmit_DMA]] | Transmit an amount of data in non-blocking mode with DMA. |
| [[HAL_SPI_Transmit_IT]] | Transmit an amount of data in non-blocking mode with Interrupt. |
| [[HAL_SPI_TxCpltCallback]] | Tx Transfer completed callback. |
| [[HAL_SPI_TxHalfCpltCallback]] | Tx Half Transfer completed callback. |
| [[HAL_SPI_TxRxCpltCallback]] | Tx and Rx Transfer completed callback. |
| [[HAL_SPI_TxRxHalfCpltCallback]] | Tx and Rx Half Transfer callback. |
| [[HAL_SPI_UnRegisterCallback]] | Unregister an SPI Callback SPI callback is redirected to the weak predefined callback |

## Related
- [[SPI]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
