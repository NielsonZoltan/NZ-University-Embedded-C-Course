---
tags: [reference, index, hal, module-smartcard]
status: stub
gen: 40595f2ebc89
---
# HAL SMARTCARD Driver

ST's high-level **HAL** driver for SMARTCARD. Source files: `stm32l4xx_hal_smartcard*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_SMARTCARDEx_BlockLength_Config]] | Update on the fly the SMARTCARD block length in RTOR register. |
| [[HAL_SMARTCARDEx_DisableFifoMode]] | Disable the FIFO mode. |
| [[HAL_SMARTCARDEx_DisableReceiverTimeOut]] | Disable the SMARTCARD receiver timeout feature. |
| [[HAL_SMARTCARDEx_EnableFifoMode]] | Enable the FIFO mode. |
| [[HAL_SMARTCARDEx_EnableReceiverTimeOut]] | Enable the SMARTCARD receiver timeout feature. |
| [[HAL_SMARTCARDEx_RxFifoFullCallback]] | SMARTCARD RX Fifo full callback. |
| [[HAL_SMARTCARDEx_SetRxFifoThreshold]] | Set the RXFIFO threshold. |
| [[HAL_SMARTCARDEx_SetTxFifoThreshold]] | Set the TXFIFO threshold. |
| [[HAL_SMARTCARDEx_TimeOut_Config]] | Update on the fly the receiver timeout value in RTOR register. |
| [[HAL_SMARTCARDEx_TxFifoEmptyCallback]] | SMARTCARD TX Fifo empty callback. |
| [[HAL_SMARTCARD_Abort]] | Abort ongoing transfers (blocking mode). |
| [[HAL_SMARTCARD_AbortCpltCallback]] | SMARTCARD Abort Complete callback. |
| [[HAL_SMARTCARD_AbortReceive]] | Abort ongoing Receive transfer (blocking mode). |
| [[HAL_SMARTCARD_AbortReceiveCpltCallback]] | SMARTCARD Abort Receive Complete callback. |
| [[HAL_SMARTCARD_AbortReceive_IT]] | Abort ongoing Receive transfer (Interrupt mode). |
| [[HAL_SMARTCARD_AbortTransmit]] | Abort ongoing Transmit transfer (blocking mode). |
| [[HAL_SMARTCARD_AbortTransmitCpltCallback]] | SMARTCARD Abort Complete callback. |
| [[HAL_SMARTCARD_AbortTransmit_IT]] | Abort ongoing Transmit transfer (Interrupt mode). |
| [[HAL_SMARTCARD_Abort_IT]] | Abort ongoing transfers (Interrupt mode). |
| [[HAL_SMARTCARD_DeInit]] | DeInitialize the SMARTCARD peripheral. |
| [[HAL_SMARTCARD_ErrorCallback]] | SMARTCARD error callback. |
| [[HAL_SMARTCARD_GetError]] | Return the SMARTCARD handle error code. |
| [[HAL_SMARTCARD_GetState]] | Return the SMARTCARD handle state. |
| [[HAL_SMARTCARD_IRQHandler]] | Handle SMARTCARD interrupt requests. |
| [[HAL_SMARTCARD_Init]] | Initialize the SMARTCARD mode according to the specified parameters in the SMARTCARD_HandleTypeDef and initialize the associated handle. |
| [[HAL_SMARTCARD_MspDeInit]] | DeInitialize the SMARTCARD MSP. |
| [[HAL_SMARTCARD_MspInit]] | Initialize the SMARTCARD MSP. |
| [[HAL_SMARTCARD_Receive]] | Receive an amount of data in blocking mode. |
| [[HAL_SMARTCARD_Receive_DMA]] | Receive an amount of data in DMA mode. |
| [[HAL_SMARTCARD_Receive_IT]] | Receive an amount of data in interrupt mode. |
| [[HAL_SMARTCARD_RegisterCallback]] | Register a User SMARTCARD Callback To be used to override the weak predefined callback |
| [[HAL_SMARTCARD_RxCpltCallback]] | Rx Transfer completed callback. |
| [[HAL_SMARTCARD_Transmit]] | Send an amount of data in blocking mode. |
| [[HAL_SMARTCARD_Transmit_DMA]] | Send an amount of data in DMA mode. |
| [[HAL_SMARTCARD_Transmit_IT]] | Send an amount of data in interrupt mode. |
| [[HAL_SMARTCARD_TxCpltCallback]] | Tx Transfer completed callback. |
| [[HAL_SMARTCARD_UnRegisterCallback]] | Unregister an SMARTCARD callback SMARTCARD callback is redirected to the weak predefined callback |

## Related
- [[Smartcard Interface]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
