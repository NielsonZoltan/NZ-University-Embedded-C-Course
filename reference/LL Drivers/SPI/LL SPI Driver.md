---
tags: [reference, index, ll, module-spi]
status: stub
gen: 5aea344424ab
---
# LL SPI Driver

ST's thin, register-level **LL** (low-layer) driver for SPI. Source files: `stm32l4xx_ll_spi*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_SPI_ClearFlag_CRCERR]] | Clear CRC error flag |
| [[LL_SPI_ClearFlag_FRE]] | Clear frame format error flag |
| [[LL_SPI_ClearFlag_MODF]] | Clear mode fault error flag |
| [[LL_SPI_ClearFlag_OVR]] | Clear overrun error flag |
| [[LL_SPI_DMA_GetRegAddr]] | Get the data register address used for DMA transfer |
| [[LL_SPI_DeInit]] | De-initialize the SPI registers to their default reset values. |
| [[LL_SPI_Disable]] | Disable SPI peripheral |
| [[LL_SPI_DisableCRC]] | Disable CRC |
| [[LL_SPI_DisableDMAReq_RX]] | Disable DMA Rx |
| [[LL_SPI_DisableDMAReq_TX]] | Disable DMA Tx |
| [[LL_SPI_DisableIT_ERR]] | Disable error interrupt |
| [[LL_SPI_DisableIT_RXNE]] | Disable Rx buffer not empty interrupt |
| [[LL_SPI_DisableIT_TXE]] | Disable Tx buffer empty interrupt |
| [[LL_SPI_DisableNSSPulseMgt]] | Disable NSS pulse management |
| [[LL_SPI_Enable]] | Enable SPI peripheral |
| [[LL_SPI_EnableCRC]] | Enable CRC |
| [[LL_SPI_EnableDMAReq_RX]] | Enable DMA Rx |
| [[LL_SPI_EnableDMAReq_TX]] | Enable DMA Tx |
| [[LL_SPI_EnableIT_ERR]] | Enable error interrupt |
| [[LL_SPI_EnableIT_RXNE]] | Enable Rx buffer not empty interrupt |
| [[LL_SPI_EnableIT_TXE]] | Enable Tx buffer empty interrupt |
| [[LL_SPI_EnableNSSPulseMgt]] | Enable NSS pulse management |
| [[LL_SPI_GetBaudRatePrescaler]] | Get baud rate prescaler |
| [[LL_SPI_GetCRCPolynomial]] | Get polynomial for CRC calculation |
| [[LL_SPI_GetCRCWidth]] | Get CRC Length |
| [[LL_SPI_GetClockPhase]] | Get clock phase |
| [[LL_SPI_GetClockPolarity]] | Get clock polarity |
| [[LL_SPI_GetDMAParity_RX]] | Get parity configuration for Last DMA reception |
| [[LL_SPI_GetDMAParity_TX]] | Get parity configuration for Last DMA transmission |
| [[LL_SPI_GetDataWidth]] | Get frame data width |
| [[LL_SPI_GetMode]] | Get SPI operation mode (Master or Slave) |
| [[LL_SPI_GetNSSMode]] | Get NSS mode |
| [[LL_SPI_GetRxCRC]] | Get Rx CRC |
| [[LL_SPI_GetRxFIFOLevel]] | Get FIFO reception Level |
| [[LL_SPI_GetRxFIFOThreshold]] | Get threshold of RXFIFO that triggers an RXNE event |
| [[LL_SPI_GetStandard]] | Get serial protocol used |
| [[LL_SPI_GetTransferBitOrder]] | Get transfer bit order |
| [[LL_SPI_GetTransferDirection]] | Get transfer direction mode |
| [[LL_SPI_GetTxCRC]] | Get Tx CRC |
| [[LL_SPI_GetTxFIFOLevel]] | Get FIFO Transmission Level |
| [[LL_SPI_Init]] | Initialize the SPI registers according to the specified parameters in SPI_InitStruct. |
| [[LL_SPI_IsActiveFlag_BSY]] | Get busy flag |
| [[LL_SPI_IsActiveFlag_CRCERR]] | Get CRC error flag |
| [[LL_SPI_IsActiveFlag_FRE]] | Get frame format error flag |
| [[LL_SPI_IsActiveFlag_MODF]] | Get mode fault error flag |
| [[LL_SPI_IsActiveFlag_OVR]] | Get overrun error flag |
| [[LL_SPI_IsActiveFlag_RXNE]] | Check if Rx buffer is not empty |
| [[LL_SPI_IsActiveFlag_TXE]] | Check if Tx buffer is empty |
| [[LL_SPI_IsEnabled]] | Check if SPI peripheral is enabled |
| [[LL_SPI_IsEnabledCRC]] | Check if CRC is enabled |
| [[LL_SPI_IsEnabledDMAReq_RX]] | Check if DMA Rx is enabled |
| [[LL_SPI_IsEnabledDMAReq_TX]] | Check if DMA Tx is enabled |
| [[LL_SPI_IsEnabledIT_ERR]] | Check if error interrupt is enabled |
| [[LL_SPI_IsEnabledIT_RXNE]] | Check if Rx buffer not empty interrupt is enabled |
| [[LL_SPI_IsEnabledIT_TXE]] | Check if Tx buffer empty interrupt |
| [[LL_SPI_IsEnabledNSSPulse]] | Check if NSS pulse is enabled |
| [[LL_SPI_ReceiveData16]] | Read 16-Bits in the data register |
| [[LL_SPI_ReceiveData8]] | Read 8-Bits in the data register |
| [[LL_SPI_SetBaudRatePrescaler]] | Set baud rate prescaler |
| [[LL_SPI_SetCRCNext]] | Set CRCNext to transfer CRC on the line |
| [[LL_SPI_SetCRCPolynomial]] | Set polynomial for CRC calculation |
| [[LL_SPI_SetCRCWidth]] | Set CRC Length |
| [[LL_SPI_SetClockPhase]] | Set clock phase |
| [[LL_SPI_SetClockPolarity]] | Set clock polarity |
| [[LL_SPI_SetDMAParity_RX]] | Set parity of Last DMA reception |
| [[LL_SPI_SetDMAParity_TX]] | Set parity of Last DMA transmission |
| [[LL_SPI_SetDataWidth]] | Set frame data width |
| [[LL_SPI_SetMode]] | Set SPI operation mode to Master or Slave |
| [[LL_SPI_SetNSSMode]] | Set NSS mode |
| [[LL_SPI_SetRxFIFOThreshold]] | Set threshold of RXFIFO that triggers an RXNE event |
| [[LL_SPI_SetStandard]] | Set serial protocol used |
| [[LL_SPI_SetTransferBitOrder]] | Set transfer bit order |
| [[LL_SPI_SetTransferDirection]] | Set transfer direction mode |
| [[LL_SPI_StructInit]] | Set each @ref LL_SPI_InitTypeDef field to default value. |
| [[LL_SPI_TransmitData16]] | Write 16-Bits in the data register |
| [[LL_SPI_TransmitData8]] | Write 8-Bits in the data register |

## Related
- [[SPI]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
