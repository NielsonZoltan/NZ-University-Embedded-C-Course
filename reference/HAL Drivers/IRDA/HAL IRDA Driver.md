---
tags: [reference, index, hal, module-irda]
status: stub
gen: 23f9168d8eeb
---
# HAL IRDA Driver

ST's high-level **HAL** driver for IRDA. Source files: `stm32l4xx_hal_irda*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_IRDA_Abort]] | Abort ongoing transfers (blocking mode). |
| [[HAL_IRDA_AbortCpltCallback]] | IRDA Abort Complete callback. |
| [[HAL_IRDA_AbortReceive]] | Abort ongoing Receive transfer (blocking mode). |
| [[HAL_IRDA_AbortReceiveCpltCallback]] | IRDA Abort Receive Complete callback. |
| [[HAL_IRDA_AbortReceive_IT]] | Abort ongoing Receive transfer (Interrupt mode). |
| [[HAL_IRDA_AbortTransmit]] | Abort ongoing Transmit transfer (blocking mode). |
| [[HAL_IRDA_AbortTransmitCpltCallback]] | IRDA Abort Complete callback. |
| [[HAL_IRDA_AbortTransmit_IT]] | Abort ongoing Transmit transfer (Interrupt mode). |
| [[HAL_IRDA_Abort_IT]] | Abort ongoing transfers (Interrupt mode). |
| [[HAL_IRDA_DMAPause]] | Pause the DMA Transfer. |
| [[HAL_IRDA_DMAResume]] | Resume the DMA Transfer. |
| [[HAL_IRDA_DMAStop]] | Stop the DMA Transfer. |
| [[HAL_IRDA_DeInit]] | DeInitialize the IRDA peripheral. |
| [[HAL_IRDA_ErrorCallback]] | IRDA error callback. |
| [[HAL_IRDA_GetError]] | Return the IRDA handle error code. |
| [[HAL_IRDA_GetState]] | Return the IRDA handle state. |
| [[HAL_IRDA_IRQHandler]] | Handle IRDA interrupt request. |
| [[HAL_IRDA_Init]] | Initialize the IRDA mode according to the specified parameters in the IRDA_InitTypeDef and initialize the associated handle. |
| [[HAL_IRDA_MspDeInit]] | DeInitialize the IRDA MSP. |
| [[HAL_IRDA_MspInit]] | Initialize the IRDA MSP. |
| [[HAL_IRDA_Receive]] | Receive an amount of data in blocking mode. |
| [[HAL_IRDA_Receive_DMA]] | Receive an amount of data in DMA mode. |
| [[HAL_IRDA_Receive_IT]] | Receive an amount of data in interrupt mode. |
| [[HAL_IRDA_RegisterCallback]] | Register a User IRDA Callback To be used to override the weak predefined callback |
| [[HAL_IRDA_RxCpltCallback]] | Rx Transfer completed callback. |
| [[HAL_IRDA_RxHalfCpltCallback]] | Rx Half Transfer complete callback. |
| [[HAL_IRDA_Transmit]] | Send an amount of data in blocking mode. |
| [[HAL_IRDA_Transmit_DMA]] | Send an amount of data in DMA mode. |
| [[HAL_IRDA_Transmit_IT]] | Send an amount of data in interrupt mode. |
| [[HAL_IRDA_TxCpltCallback]] | Tx Transfer completed callback. |
| [[HAL_IRDA_TxHalfCpltCallback]] | Tx Half Transfer completed callback. |
| [[HAL_IRDA_UnRegisterCallback]] | Unregister an IRDA callback IRDA callback is redirected to the weak predefined callback |

## Related
- [[IrDA]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
