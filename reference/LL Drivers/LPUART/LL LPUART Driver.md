---
tags: [reference, index, ll, module-lpuart]
status: stub
gen: 36d5e70db075
---
# LL LPUART Driver

ST's thin, register-level **LL** (low-layer) driver for LPUART. Source files: `stm32l4xx_ll_lpuart*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_LPUART_ClearFlag_CM]] | Clear Character Match Flag |
| [[LL_LPUART_ClearFlag_FE]] | Clear Framing Error Flag |
| [[LL_LPUART_ClearFlag_IDLE]] | Clear IDLE line detected Flag |
| [[LL_LPUART_ClearFlag_NE]] | Clear Noise detected Flag |
| [[LL_LPUART_ClearFlag_ORE]] | Clear OverRun Error Flag |
| [[LL_LPUART_ClearFlag_PE]] | Clear Parity Error Flag |
| [[LL_LPUART_ClearFlag_TC]] | Clear Transmission Complete Flag |
| [[LL_LPUART_ClearFlag_WKUP]] | Clear Wake Up from stop mode Flag |
| [[LL_LPUART_ClearFlag_nCTS]] | Clear CTS Interrupt Flag |
| [[LL_LPUART_ConfigCharacter]] | Configure Character frame format (Datawidth, Parity control, Stop Bits) |
| [[LL_LPUART_ConfigFIFOsThreshold]] | Configure TX and RX FIFOs Threshold |
| [[LL_LPUART_ConfigNodeAddress]] | Set Address of the LPUART node. |
| [[LL_LPUART_DMA_GetRegAddr]] | Get the LPUART data register address used for DMA transfer |
| [[LL_LPUART_DeInit]] | De-initialize LPUART registers (Registers restored to their default values). |
| [[LL_LPUART_Disable]] | LPUART Disable |
| [[LL_LPUART_DisableCTSHWFlowCtrl]] | Disable CTS HW Flow Control |
| [[LL_LPUART_DisableClockInStopMode]] | LPUART clock disabled in STOP Mode |
| [[LL_LPUART_DisableDEMode]] | Disable Driver Enable (DE) Mode |
| [[LL_LPUART_DisableDMADeactOnRxErr]] | Disable DMA Disabling on Reception Error |
| [[LL_LPUART_DisableDMAReq_RX]] | Disable DMA Mode for reception |
| [[LL_LPUART_DisableDMAReq_TX]] | Disable DMA Mode for transmission |
| [[LL_LPUART_DisableDirectionRx]] | Receiver Disable |
| [[LL_LPUART_DisableDirectionTx]] | Transmitter Disable |
| [[LL_LPUART_DisableFIFO]] | FIFO Mode Disable |
| [[LL_LPUART_DisableHalfDuplex]] | Disable Single Wire Half-Duplex mode |
| [[LL_LPUART_DisableIT_CM]] | Disable Character Match Interrupt |
| [[LL_LPUART_DisableIT_CTS]] | Disable CTS Interrupt |
| [[LL_LPUART_DisableIT_ERROR]] | Disable Error Interrupt |
| [[LL_LPUART_DisableIT_IDLE]] | Disable IDLE Interrupt |
| [[LL_LPUART_DisableIT_PE]] | Disable Parity Error Interrupt |
| [[LL_LPUART_DisableIT_RXFF]] | Disable RX FIFO Full Interrupt |
| [[LL_LPUART_DisableIT_RXFT]] | Disable RX FIFO Threshold Interrupt |
| [[LL_LPUART_DisableIT_RXNE]] | Disable RX Not Empty Interrupt |
| [[LL_LPUART_DisableIT_RXNE_RXFNE]] | Disable RX Not Empty and RX FIFO Not Empty Interrupt |
| [[LL_LPUART_DisableIT_TC]] | Disable Transmission Complete Interrupt |
| [[LL_LPUART_DisableIT_TXE]] | Disable TX Empty Interrupt |
| [[LL_LPUART_DisableIT_TXE_TXFNF]] | Disable TX Empty and TX FIFO Not Full Interrupt |
| [[LL_LPUART_DisableIT_TXFE]] | Disable TX FIFO Empty Interrupt |
| [[LL_LPUART_DisableIT_TXFT]] | Disable TX FIFO Threshold Interrupt |
| [[LL_LPUART_DisableIT_WKUP]] | Disable Wake Up from Stop Mode Interrupt |
| [[LL_LPUART_DisableInStopMode]] | LPUART disabled in STOP Mode |
| [[LL_LPUART_DisableMuteMode]] | Prevent Mute Mode use. Set Receiver in active mode permanently. |
| [[LL_LPUART_DisableOverrunDetect]] | Disable Overrun detection |
| [[LL_LPUART_DisableRTSHWFlowCtrl]] | Disable RTS HW Flow Control |
| [[LL_LPUART_Enable]] | LPUART Enable |
| [[LL_LPUART_EnableCTSHWFlowCtrl]] | Enable CTS HW Flow Control |
| [[LL_LPUART_EnableClockInStopMode]] | LPUART Clock enabled in STOP Mode |
| [[LL_LPUART_EnableDEMode]] | Enable Driver Enable (DE) Mode |
| [[LL_LPUART_EnableDMADeactOnRxErr]] | Enable DMA Disabling on Reception Error |
| [[LL_LPUART_EnableDMAReq_RX]] | Enable DMA Mode for reception |
| [[LL_LPUART_EnableDMAReq_TX]] | Enable DMA Mode for transmission |
| [[LL_LPUART_EnableDirectionRx]] | Receiver Enable (Receiver is enabled and begins searching for a start bit) |
| [[LL_LPUART_EnableDirectionTx]] | Transmitter Enable |
| [[LL_LPUART_EnableFIFO]] | FIFO Mode Enable |
| [[LL_LPUART_EnableHalfDuplex]] | Enable Single Wire Half-Duplex mode |
| [[LL_LPUART_EnableIT_CM]] | Enable Character Match Interrupt |
| [[LL_LPUART_EnableIT_CTS]] | Enable CTS Interrupt |
| [[LL_LPUART_EnableIT_ERROR]] | Enable Error Interrupt |
| [[LL_LPUART_EnableIT_IDLE]] | Enable IDLE Interrupt |
| [[LL_LPUART_EnableIT_PE]] | Enable Parity Error Interrupt |
| [[LL_LPUART_EnableIT_RXFF]] | Enable RX FIFO Full Interrupt |
| [[LL_LPUART_EnableIT_RXFT]] | Enable RX FIFO Threshold Interrupt |
| [[LL_LPUART_EnableIT_RXNE]] | Enable RX Not Empty Interrupt |
| [[LL_LPUART_EnableIT_RXNE_RXFNE]] | Enable RX Not Empty and RX FIFO Not Empty Interrupt |
| [[LL_LPUART_EnableIT_TC]] | Enable Transmission Complete Interrupt |
| [[LL_LPUART_EnableIT_TXE]] | Enable TX Empty Interrupt |
| [[LL_LPUART_EnableIT_TXE_TXFNF]] | Enable TX Empty and TX FIFO Not Full Interrupt |
| [[LL_LPUART_EnableIT_TXFE]] | Enable TX FIFO Empty Interrupt |
| [[LL_LPUART_EnableIT_TXFT]] | Enable TX FIFO Threshold Interrupt |
| [[LL_LPUART_EnableIT_WKUP]] | Enable Wake Up from Stop Mode Interrupt |
| [[LL_LPUART_EnableInStopMode]] | LPUART enabled in STOP Mode |
| [[LL_LPUART_EnableMuteMode]] | Allow switch between Mute Mode and Active mode |
| [[LL_LPUART_EnableOverrunDetect]] | Enable Overrun detection |
| [[LL_LPUART_EnableRTSHWFlowCtrl]] | Enable RTS HW Flow Control |
| [[LL_LPUART_GetBinaryDataLogic]] | Retrieve Binary data configuration |
| [[LL_LPUART_GetDEAssertionTime]] | Return DEAT (Driver Enable Assertion Time) |
| [[LL_LPUART_GetDEDeassertionTime]] | Return DEDT (Driver Enable De-Assertion Time) |
| [[LL_LPUART_GetDESignalPolarity]] | Return Driver Enable Polarity |
| [[LL_LPUART_GetDataWidth]] | Return Word length (i.e. nb of data bits, excluding start and stop bits) |
| [[LL_LPUART_GetHWFlowCtrl]] | Return HW Flow Control configuration (both CTS and RTS) |
| [[LL_LPUART_GetNodeAddress]] | Return 8 bit Address of the LPUART node as set in ADD field of CR2. |
| [[LL_LPUART_GetNodeAddressLen]] | Return Length of Node Address used in Address Detection mode (7-bit or 4-bit) |
| [[LL_LPUART_GetParity]] | Return Parity configuration (enabled/disabled and parity mode if enabled) |
| [[LL_LPUART_GetPrescaler]] | Retrieve the Clock source prescaler for baudrate generator and oversampling |
| [[LL_LPUART_GetRXFIFOThreshold]] | Return RX FIFO Threshold Configuration |
| [[LL_LPUART_GetRXPinLevel]] | Retrieve RX pin active level logic configuration |
| [[LL_LPUART_GetStopBitsLength]] | Retrieve the length of the stop bits |
| [[LL_LPUART_GetTXFIFOThreshold]] | Return TX FIFO Threshold Configuration |
| [[LL_LPUART_GetTXPinLevel]] | Retrieve TX pin active level logic configuration |
| [[LL_LPUART_GetTXRXSwap]] | Retrieve TX/RX pins swapping configuration. |
| [[LL_LPUART_GetTransferBitOrder]] | Return transfer bit order (either Less or Most Significant Bit First) |
| [[LL_LPUART_GetTransferDirection]] | Return enabled/disabled states of Transmitter and Receiver |
| [[LL_LPUART_GetWKUPType]] | Return event type for Wake UP Interrupt Flag (WUS[1:0] bits) |
| [[LL_LPUART_GetWakeUpMethod]] | Return Receiver Wake Up method from Mute mode |
| [[LL_LPUART_Init]] | Initialize LPUART registers according to the specified parameters in LPUART_InitStruct. |
| [[LL_LPUART_IsActiveFlag_BUSY]] | Check if the LPUART Busy Flag is set or not |
| [[LL_LPUART_IsActiveFlag_CM]] | Check if the LPUART Character Match Flag is set or not |
| [[LL_LPUART_IsActiveFlag_CTS]] | Check if the LPUART CTS Flag is set or not |
| [[LL_LPUART_IsActiveFlag_FE]] | Check if the LPUART Framing Error Flag is set or not |
| [[LL_LPUART_IsActiveFlag_IDLE]] | Check if the LPUART IDLE line detected Flag is set or not |
| [[LL_LPUART_IsActiveFlag_NE]] | Check if the LPUART Noise error detected Flag is set or not |
| [[LL_LPUART_IsActiveFlag_ORE]] | Check if the LPUART OverRun Error Flag is set or not |
| [[LL_LPUART_IsActiveFlag_PE]] | Check if the LPUART Parity Error Flag is set or not |
| [[LL_LPUART_IsActiveFlag_REACK]] | Check if the LPUART Receive Enable Acknowledge Flag is set or not |
| [[LL_LPUART_IsActiveFlag_RWU]] | Check if the LPUART Receive Wake Up from mute mode Flag is set or not |
| [[LL_LPUART_IsActiveFlag_RXFF]] | Check if the LPUART RX FIFO Full Flag is set or not |
| [[LL_LPUART_IsActiveFlag_RXFT]] | Check if the LPUART RX FIFO Threshold Flag is set or not |
| [[LL_LPUART_IsActiveFlag_RXNE]] | Check if the LPUART Read Data Register Not Empty Flag is set or not |
| [[LL_LPUART_IsActiveFlag_RXNE_RXFNE]] | Check if the LPUART Read Data Register or LPUART RX FIFO Not Empty Flag is set or not |
| [[LL_LPUART_IsActiveFlag_SBK]] | Check if the LPUART Send Break Flag is set or not |
| [[LL_LPUART_IsActiveFlag_TC]] | Check if the LPUART Transmission Complete Flag is set or not |
| [[LL_LPUART_IsActiveFlag_TEACK]] | Check if the LPUART Transmit Enable Acknowledge Flag is set or not |
| [[LL_LPUART_IsActiveFlag_TXE]] | Check if the LPUART Transmit Data Register Empty Flag is set or not |
| [[LL_LPUART_IsActiveFlag_TXE_TXFNF]] | Check if the LPUART Transmit Data Register Empty or LPUART TX FIFO Not Full Flag is set or not |
| [[LL_LPUART_IsActiveFlag_TXFE]] | Check if the LPUART TX FIFO Empty Flag is set or not |
| [[LL_LPUART_IsActiveFlag_TXFT]] | Check if the LPUART TX FIFO Threshold Flag is set or not |
| [[LL_LPUART_IsActiveFlag_WKUP]] | Check if the LPUART Wake Up from stop mode Flag is set or not |
| [[LL_LPUART_IsActiveFlag_nCTS]] | Check if the LPUART CTS interrupt Flag is set or not |
| [[LL_LPUART_IsClockEnabledInStopMode]] | Indicate if LPUART clock is enabled in STOP Mode |
| [[LL_LPUART_IsEnabled]] | Indicate if LPUART is enabled |
| [[LL_LPUART_IsEnabledDEMode]] | Indicate if Driver Enable (DE) Mode is enabled |
| [[LL_LPUART_IsEnabledDMADeactOnRxErr]] | Indicate if DMA Disabling on Reception Error is disabled |
| [[LL_LPUART_IsEnabledDMAReq_RX]] | Check if DMA Mode is enabled for reception |
| [[LL_LPUART_IsEnabledDMAReq_TX]] | Check if DMA Mode is enabled for transmission |
| [[LL_LPUART_IsEnabledFIFO]] | Indicate if FIFO Mode is enabled |
| [[LL_LPUART_IsEnabledHalfDuplex]] | Indicate if Single Wire Half-Duplex mode is enabled |
| [[LL_LPUART_IsEnabledIT_CM]] | Check if the LPUART Character Match Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_CTS]] | Check if the LPUART CTS Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_ERROR]] | Check if the LPUART Error Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_IDLE]] | Check if the LPUART IDLE Interrupt source is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_PE]] | Check if the LPUART Parity Error Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_RXFF]] | Check if the LPUART RX FIFO Full Interrupt is enabled or disabled |
| [[LL_LPUART_IsEnabledIT_RXFT]] | Check if LPUART RX FIFO Threshold Interrupt is enabled or disabled |
| [[LL_LPUART_IsEnabledIT_RXNE]] | Check if the LPUART RX Not Empty Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_RXNE_RXFNE]] | Check if the LPUART RX Not Empty and LPUART RX FIFO Not Empty Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_TC]] | Check if the LPUART Transmission Complete Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_TXE]] | Check if the LPUART TX Empty Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledIT_TXE_TXFNF]] | Check if the LPUART TX Empty and LPUART TX FIFO Not Full Interrupt is enabled or disabled |
| [[LL_LPUART_IsEnabledIT_TXFE]] | Check if the LPUART TX FIFO Empty Interrupt is enabled or disabled |
| [[LL_LPUART_IsEnabledIT_TXFT]] | Check if LPUART TX FIFO Threshold Interrupt is enabled or disabled |
| [[LL_LPUART_IsEnabledIT_WKUP]] | Check if the LPUART Wake Up from Stop Mode Interrupt is enabled or disabled. |
| [[LL_LPUART_IsEnabledInStopMode]] | Indicate if LPUART is enabled in STOP Mode (able to wake up MCU from Stop mode or not) |
| [[LL_LPUART_IsEnabledMuteMode]] | Indicate if switch between Mute Mode and Active mode is allowed |
| [[LL_LPUART_IsEnabledOverrunDetect]] | Indicate if Overrun detection is enabled |
| [[LL_LPUART_ReceiveData8]] | Read Receiver Data register (Receive Data value, 8 bits) |
| [[LL_LPUART_ReceiveData9]] | Read Receiver Data register (Receive Data value, 9 bits) |
| [[LL_LPUART_RequestBreakSending]] | Request Break sending |
| [[LL_LPUART_RequestEnterMuteMode]] | Put LPUART in mute mode and set the RWU flag |
| [[LL_LPUART_RequestRxDataFlush]] | Request a Receive Data and FIFO flush Request a Receive Data flush |
| [[LL_LPUART_RequestTxDataFlush]] | Request a Transmit data FIFO flush |
| [[LL_LPUART_SetBinaryDataLogic]] | Configure Binary data logic. |
| [[LL_LPUART_SetDEAssertionTime]] | Set DEAT (Driver Enable Assertion Time), Time value expressed on 5 bits ([4:0] bits). |
| [[LL_LPUART_SetDEDeassertionTime]] | Set DEDT (Driver Enable De-Assertion Time), Time value expressed on 5 bits ([4:0] bits). |
| [[LL_LPUART_SetDESignalPolarity]] | Select Driver Enable Polarity |
| [[LL_LPUART_SetDataWidth]] | Set Word length (nb of data bits, excluding start and stop bits) |
| [[LL_LPUART_SetHWFlowCtrl]] | Configure HW Flow Control mode (both CTS and RTS) |
| [[LL_LPUART_SetParity]] | Configure Parity (enabled/disabled and parity mode if enabled) |
| [[LL_LPUART_SetPrescaler]] | Configure Clock source prescaler for baudrate generator and oversampling |
| [[LL_LPUART_SetRXFIFOThreshold]] | Configure RX FIFO Threshold |
| [[LL_LPUART_SetRXPinLevel]] | Configure RX pin active level logic |
| [[LL_LPUART_SetStopBitsLength]] | Set the length of the stop bits |
| [[LL_LPUART_SetTXFIFOThreshold]] | Configure TX FIFO Threshold |
| [[LL_LPUART_SetTXPinLevel]] | Configure TX pin active level logic |
| [[LL_LPUART_SetTXRXSwap]] | Configure TX/RX pins swapping setting. |
| [[LL_LPUART_SetTransferBitOrder]] | Configure transfer bit order (either Less or Most Significant Bit First) |
| [[LL_LPUART_SetTransferDirection]] | Configure simultaneously enabled/disabled states of Transmitter and Receiver |
| [[LL_LPUART_SetWKUPType]] | Select event type for Wake UP Interrupt Flag (WUS[1:0] bits) |
| [[LL_LPUART_SetWakeUpMethod]] | Set Receiver Wake Up method from Mute mode. |
| [[LL_LPUART_StructInit]] | Set each @ref LL_LPUART_InitTypeDef field to default value. |
| [[LL_LPUART_TransmitData8]] | Write in Transmitter Data Register (Transmit Data value, 8 bits) |
| [[LL_LPUART_TransmitData9]] | Write in Transmitter Data Register (Transmit Data value, 9 bits) |

## Related
- [[LPUART]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
