---
tags: [reference, index, hal, module-usart]
status: stub
gen: a853d36bcd46
---
# HAL USART Driver

ST's high-level **HAL** driver for USART. Source files: `stm32l4xx_hal_usart*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_USARTEx_ConfigNSS]] | Configure the Slave Select input pin (NSS). |
| [[HAL_USARTEx_DisableFifoMode]] | Disable the FIFO mode. |
| [[HAL_USARTEx_DisableSlaveMode]] | Disable the SPI slave mode. |
| [[HAL_USARTEx_EnableFifoMode]] | Enable the FIFO mode. |
| [[HAL_USARTEx_EnableSlaveMode]] | Enable the SPI slave mode. |
| [[HAL_USARTEx_RxFifoFullCallback]] | USART RX Fifo full callback. |
| [[HAL_USARTEx_SetRxFifoThreshold]] | Set the RXFIFO threshold. |
| [[HAL_USARTEx_SetTxFifoThreshold]] | Set the TXFIFO threshold. |
| [[HAL_USARTEx_TxFifoEmptyCallback]] | USART TX Fifo empty callback. |
| [[HAL_USART_Abort]] | Abort ongoing transfers (blocking mode). |
| [[HAL_USART_AbortCpltCallback]] | USART Abort Complete callback. |
| [[HAL_USART_Abort_IT]] | Abort ongoing transfers (Interrupt mode). |
| [[HAL_USART_DMAPause]] | Pause the DMA Transfer. |
| [[HAL_USART_DMAResume]] | Resume the DMA Transfer. |
| [[HAL_USART_DMAStop]] | Stop the DMA Transfer. |
| [[HAL_USART_DeInit]] | DeInitialize the USART peripheral. |
| [[HAL_USART_ErrorCallback]] | USART error callback. |
| [[HAL_USART_GetError]] | Return the USART error code. |
| [[HAL_USART_GetState]] | Return the USART handle state. |
| [[HAL_USART_IRQHandler]] | Handle USART interrupt request. |
| [[HAL_USART_Init]] | Initialize the USART mode according to the specified parameters in the USART_InitTypeDef and initialize the associated handle. |
| [[HAL_USART_MspDeInit]] | DeInitialize the USART MSP. |
| [[HAL_USART_MspInit]] | Initialize the USART MSP. |
| [[HAL_USART_Receive]] | Receive an amount of data in blocking mode. |
| [[HAL_USART_Receive_DMA]] | Receive an amount of data in DMA mode. |
| [[HAL_USART_Receive_IT]] | Receive an amount of data in interrupt mode. |
| [[HAL_USART_RegisterCallback]] | Register a User USART Callback To be used to override the weak predefined callback |
| [[HAL_USART_RxCpltCallback]] | Rx Transfer completed callback. |
| [[HAL_USART_RxHalfCpltCallback]] | Rx Half Transfer completed callback. |
| [[HAL_USART_Transmit]] | Simplex send an amount of data in blocking mode. |
| [[HAL_USART_TransmitReceive]] | Full-Duplex Send and Receive an amount of data in blocking mode. |
| [[HAL_USART_TransmitReceive_DMA]] | Full-Duplex Transmit Receive an amount of data in non-blocking mode. |
| [[HAL_USART_TransmitReceive_IT]] | Full-Duplex Send and Receive an amount of data in interrupt mode. |
| [[HAL_USART_Transmit_DMA]] | Send an amount of data in DMA mode. |
| [[HAL_USART_Transmit_IT]] | Send an amount of data in interrupt mode. |
| [[HAL_USART_TxCpltCallback]] | Tx Transfer completed callback. |
| [[HAL_USART_TxHalfCpltCallback]] | Tx Half Transfer completed callback. |
| [[HAL_USART_TxRxCpltCallback]] | Tx/Rx Transfers completed callback for the non-blocking process. |
| [[HAL_USART_UnRegisterCallback]] | Unregister an USART Callback USART callaback is redirected to the weak predefined callback |

## Related
- [[USART]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
