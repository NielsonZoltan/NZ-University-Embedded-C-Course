---
tags: [reference, index, ll, module-usart]
status: stub
gen: 0a2191697080
---
# LL USART Driver

ST's thin, register-level **LL** (low-layer) driver for USART. Source files: `stm32l4xx_ll_usart*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_USART_ClearFlag_CM]] | Clear Character Match Flag |
| [[LL_USART_ClearFlag_EOB]] | Clear End Of Block Flag |
| [[LL_USART_ClearFlag_FE]] | Clear Framing Error Flag |
| [[LL_USART_ClearFlag_IDLE]] | Clear IDLE line detected Flag |
| [[LL_USART_ClearFlag_LBD]] | Clear LIN Break Detection Flag |
| [[LL_USART_ClearFlag_NE]] | Clear Noise Error detected Flag |
| [[LL_USART_ClearFlag_ORE]] | Clear OverRun Error Flag |
| [[LL_USART_ClearFlag_PE]] | Clear Parity Error Flag |
| [[LL_USART_ClearFlag_RTO]] | Clear Receiver Time Out Flag |
| [[LL_USART_ClearFlag_TC]] | Clear Transmission Complete Flag |
| [[LL_USART_ClearFlag_TCBGT]] | Clear Smartcard Transmission Complete Before Guard Time Flag |
| [[LL_USART_ClearFlag_TXFE]] | Clear TX FIFO Empty Flag |
| [[LL_USART_ClearFlag_UDR]] | Clear SPI Slave Underrun Flag |
| [[LL_USART_ClearFlag_WKUP]] | Clear Wake Up from stop mode Flag |
| [[LL_USART_ClearFlag_nCTS]] | Clear CTS Interrupt Flag |
| [[LL_USART_ClockInit]] | Initialize USART Clock related settings according to the specified parameters in the USART_ClockInitStruct. |
| [[LL_USART_ClockStructInit]] | Set each field of a @ref LL_USART_ClockInitTypeDef type structure to default value. |
| [[LL_USART_ConfigAsyncMode]] | Perform basic configuration of USART for enabling use in Asynchronous Mode (UART) |
| [[LL_USART_ConfigCharacter]] | Configure Character frame format (Datawidth, Parity control, Stop Bits) |
| [[LL_USART_ConfigClock]] | Configure Clock signal format (Phase Polarity and choice about output of last bit clock pulse) |
| [[LL_USART_ConfigFIFOsThreshold]] | Configure TX and RX FIFOs Threshold |
| [[LL_USART_ConfigHalfDuplexMode]] | Perform basic configuration of USART for enabling use in Half Duplex Mode |
| [[LL_USART_ConfigIrdaMode]] | Perform basic configuration of USART for enabling use in Irda Mode |
| [[LL_USART_ConfigLINMode]] | Perform basic configuration of USART for enabling use in LIN Mode |
| [[LL_USART_ConfigMultiProcessMode]] | Perform basic configuration of USART for enabling use in Multi processor Mode (several USARTs connected in a network, one of the USARTs can be the master, its TX output connected to the RX inputs of the other slaves USARTs). |
| [[LL_USART_ConfigNodeAddress]] | Set Address of the USART node. |
| [[LL_USART_ConfigSmartcardMode]] | Perform basic configuration of USART for enabling use in Smartcard Mode |
| [[LL_USART_ConfigSyncMode]] | Perform basic configuration of USART for enabling use in Synchronous Mode |
| [[LL_USART_DMA_GetRegAddr]] | Get the data register address used for DMA transfer |
| [[LL_USART_DeInit]] | De-initialize USART registers (Registers restored to their default values). |
| [[LL_USART_Disable]] | USART Disable (all USART prescalers and outputs are disabled) |
| [[LL_USART_DisableAutoBaudRate]] | Disable Auto Baud-Rate Detection |
| [[LL_USART_DisableCTSHWFlowCtrl]] | Disable CTS HW Flow Control |
| [[LL_USART_DisableClockInStopMode]] | USART clock disabled in STOP Mode |
| [[LL_USART_DisableDEMode]] | Disable Driver Enable (DE) Mode |
| [[LL_USART_DisableDMADeactOnRxErr]] | Disable DMA Disabling on Reception Error |
| [[LL_USART_DisableDMAReq_RX]] | Disable DMA Mode for reception |
| [[LL_USART_DisableDMAReq_TX]] | Disable DMA Mode for transmission |
| [[LL_USART_DisableDirectionRx]] | Receiver Disable |
| [[LL_USART_DisableDirectionTx]] | Transmitter Disable |
| [[LL_USART_DisableFIFO]] | FIFO Mode Disable |
| [[LL_USART_DisableHalfDuplex]] | Disable Single Wire Half-Duplex mode |
| [[LL_USART_DisableIT_CM]] | Disable Character Match Interrupt |
| [[LL_USART_DisableIT_CTS]] | Disable CTS Interrupt |
| [[LL_USART_DisableIT_EOB]] | Disable End Of Block Interrupt |
| [[LL_USART_DisableIT_ERROR]] | Disable Error Interrupt |
| [[LL_USART_DisableIT_IDLE]] | Disable IDLE Interrupt |
| [[LL_USART_DisableIT_LBD]] | Disable LIN Break Detection Interrupt |
| [[LL_USART_DisableIT_PE]] | Disable Parity Error Interrupt |
| [[LL_USART_DisableIT_RTO]] | Disable Receiver Timeout Interrupt |
| [[LL_USART_DisableIT_RXFF]] | Disable RX FIFO Full Interrupt |
| [[LL_USART_DisableIT_RXFT]] | Disable RX FIFO Threshold Interrupt |
| [[LL_USART_DisableIT_RXNE]] | Disable RX Not Empty Interrupt |
| [[LL_USART_DisableIT_RXNE_RXFNE]] | Disable RX Not Empty and RX FIFO Not Empty Interrupt |
| [[LL_USART_DisableIT_TC]] | Disable Transmission Complete Interrupt |
| [[LL_USART_DisableIT_TCBGT]] | Disable Smartcard Transmission Complete Before Guard Time Interrupt |
| [[LL_USART_DisableIT_TXE]] | Disable TX Empty Interrupt |
| [[LL_USART_DisableIT_TXE_TXFNF]] | Disable TX Empty and TX FIFO Not Full Interrupt |
| [[LL_USART_DisableIT_TXFE]] | Disable TX FIFO Empty Interrupt |
| [[LL_USART_DisableIT_TXFT]] | Disable TX FIFO Threshold Interrupt |
| [[LL_USART_DisableIT_WKUP]] | Disable Wake Up from Stop Mode Interrupt |
| [[LL_USART_DisableInStopMode]] | USART disabled in STOP Mode. |
| [[LL_USART_DisableIrda]] | Disable IrDA mode |
| [[LL_USART_DisableLIN]] | Disable LIN mode |
| [[LL_USART_DisableMuteMode]] | Prevent Mute Mode use. Set Receiver in active mode permanently. |
| [[LL_USART_DisableOneBitSamp]] | Disable One bit sampling method |
| [[LL_USART_DisableOverrunDetect]] | Disable Overrun detection |
| [[LL_USART_DisableRTSHWFlowCtrl]] | Disable RTS HW Flow Control |
| [[LL_USART_DisableRxTimeout]] | Disable Receiver Timeout |
| [[LL_USART_DisableSCLKOutput]] | Disable Clock output on SCLK pin |
| [[LL_USART_DisableSPISlave]] | Disable SPI Synchronous Slave mode |
| [[LL_USART_DisableSPISlaveSelect]] | Disable SPI Slave Selection using NSS input pin |
| [[LL_USART_DisableSmartcard]] | Disable Smartcard mode |
| [[LL_USART_DisableSmartcardNACK]] | Disable Smartcard NACK transmission |
| [[LL_USART_Enable]] | USART Enable |
| [[LL_USART_EnableAutoBaudRate]] | Enable Auto Baud-Rate Detection |
| [[LL_USART_EnableCTSHWFlowCtrl]] | Enable CTS HW Flow Control |
| [[LL_USART_EnableClockInStopMode]] | USART Clock enabled in STOP Mode |
| [[LL_USART_EnableDEMode]] | Enable Driver Enable (DE) Mode |
| [[LL_USART_EnableDMADeactOnRxErr]] | Enable DMA Disabling on Reception Error |
| [[LL_USART_EnableDMAReq_RX]] | Enable DMA Mode for reception |
| [[LL_USART_EnableDMAReq_TX]] | Enable DMA Mode for transmission |
| [[LL_USART_EnableDirectionRx]] | Receiver Enable (Receiver is enabled and begins searching for a start bit) |
| [[LL_USART_EnableDirectionTx]] | Transmitter Enable |
| [[LL_USART_EnableFIFO]] | FIFO Mode Enable |
| [[LL_USART_EnableHalfDuplex]] | Enable Single Wire Half-Duplex mode |
| [[LL_USART_EnableIT_CM]] | Enable Character Match Interrupt |
| [[LL_USART_EnableIT_CTS]] | Enable CTS Interrupt |
| [[LL_USART_EnableIT_EOB]] | Enable End Of Block Interrupt |
| [[LL_USART_EnableIT_ERROR]] | Enable Error Interrupt |
| [[LL_USART_EnableIT_IDLE]] | Enable IDLE Interrupt |
| [[LL_USART_EnableIT_LBD]] | Enable LIN Break Detection Interrupt |
| [[LL_USART_EnableIT_PE]] | Enable Parity Error Interrupt |
| [[LL_USART_EnableIT_RTO]] | Enable Receiver Timeout Interrupt |
| [[LL_USART_EnableIT_RXFF]] | Enable RX FIFO Full Interrupt |
| [[LL_USART_EnableIT_RXFT]] | Enable RX FIFO Threshold Interrupt |
| [[LL_USART_EnableIT_RXNE]] | Enable RX Not Empty Interrupt |
| [[LL_USART_EnableIT_RXNE_RXFNE]] | Enable RX Not Empty and RX FIFO Not Empty Interrupt |
| [[LL_USART_EnableIT_TC]] | Enable Transmission Complete Interrupt |
| [[LL_USART_EnableIT_TCBGT]] | Enable Smartcard Transmission Complete Before Guard Time Interrupt |
| [[LL_USART_EnableIT_TXE]] | Enable TX Empty Interrupt |
| [[LL_USART_EnableIT_TXE_TXFNF]] | Enable TX Empty and TX FIFO Not Full Interrupt |
| [[LL_USART_EnableIT_TXFE]] | Enable TX FIFO Empty Interrupt |
| [[LL_USART_EnableIT_TXFT]] | Enable TX FIFO Threshold Interrupt |
| [[LL_USART_EnableIT_WKUP]] | Enable Wake Up from Stop Mode Interrupt |
| [[LL_USART_EnableInStopMode]] | USART enabled in STOP Mode. |
| [[LL_USART_EnableIrda]] | Enable IrDA mode |
| [[LL_USART_EnableLIN]] | Enable LIN mode |
| [[LL_USART_EnableMuteMode]] | Allow switch between Mute Mode and Active mode |
| [[LL_USART_EnableOneBitSamp]] | Enable One bit sampling method |
| [[LL_USART_EnableOverrunDetect]] | Enable Overrun detection |
| [[LL_USART_EnableRTSHWFlowCtrl]] | Enable RTS HW Flow Control |
| [[LL_USART_EnableRxTimeout]] | Enable Receiver Timeout |
| [[LL_USART_EnableSCLKOutput]] | Enable Clock output on SCLK pin |
| [[LL_USART_EnableSPISlave]] | Enable SPI Synchronous Slave mode |
| [[LL_USART_EnableSPISlaveSelect]] | Enable SPI Slave Selection using NSS input pin |
| [[LL_USART_EnableSmartcard]] | Enable Smartcard mode |
| [[LL_USART_EnableSmartcardNACK]] | Enable Smartcard NACK transmission |
| [[LL_USART_GetAutoBaudRateMode]] | Return Auto Baud-Rate mode |
| [[LL_USART_GetBinaryDataLogic]] | Retrieve Binary data configuration |
| [[LL_USART_GetBlockLength]] | Get Block Length value in reception |
| [[LL_USART_GetClockPhase]] | Return phase of the clock output on the SCLK pin in synchronous mode |
| [[LL_USART_GetClockPolarity]] | Return polarity of the clock output on the SCLK pin in synchronous mode |
| [[LL_USART_GetDEAssertionTime]] | Return DEAT (Driver Enable Assertion Time) |
| [[LL_USART_GetDEDeassertionTime]] | Return DEDT (Driver Enable De-Assertion Time) |
| [[LL_USART_GetDESignalPolarity]] | Return Driver Enable Polarity |
| [[LL_USART_GetDataWidth]] | Return Word length (i.e. nb of data bits, excluding start and stop bits) |
| [[LL_USART_GetHWFlowCtrl]] | Return HW Flow Control configuration (both CTS and RTS) |
| [[LL_USART_GetIrdaPowerMode]] | Retrieve IrDA Power Mode configuration (Normal or Low Power) |
| [[LL_USART_GetIrdaPrescaler]] | Return Irda prescaler value, used for dividing the USART clock source to achieve the Irda Low Power frequency (8 bits value) |
| [[LL_USART_GetLINBrkDetectionLen]] | Return LIN Break Detection Length |
| [[LL_USART_GetLastClkPulseOutput]] | Retrieve Clock pulse of the last data bit output configuration (Last bit Clock pulse output to the SCLK pin or not) |
| [[LL_USART_GetNodeAddress]] | Return 8 bit Address of the USART node as set in ADD field of CR2. |
| [[LL_USART_GetNodeAddressLen]] | Return Length of Node Address used in Address Detection mode (7-bit or 4-bit) |
| [[LL_USART_GetOverSampling]] | Return Oversampling mode |
| [[LL_USART_GetParity]] | Return Parity configuration (enabled/disabled and parity mode if enabled) |
| [[LL_USART_GetPrescaler]] | Retrieve the Clock source prescaler for baudrate generator and oversampling |
| [[LL_USART_GetRXFIFOThreshold]] | Return RX FIFO Threshold Configuration |
| [[LL_USART_GetRXPinLevel]] | Retrieve RX pin active level logic configuration |
| [[LL_USART_GetRxTimeout]] | Get Receiver Time Out Value (expressed in nb of bits duration) |
| [[LL_USART_GetSmartcardAutoRetryCount]] | Return Smartcard Auto-Retry Count value (SCARCNT[2:0] bits) |
| [[LL_USART_GetSmartcardGuardTime]] | Return Smartcard Guard time value, expressed in nb of baud clocks periods (GT[7:0] bits : Guard time value) |
| [[LL_USART_GetSmartcardPrescaler]] | Return Smartcard prescaler value, used for dividing the USART clock source to provide the SMARTCARD Clock (5 bits value) |
| [[LL_USART_GetStopBitsLength]] | Retrieve the length of the stop bits |
| [[LL_USART_GetTXFIFOThreshold]] | Return TX FIFO Threshold Configuration |
| [[LL_USART_GetTXPinLevel]] | Retrieve TX pin active level logic configuration |
| [[LL_USART_GetTXRXSwap]] | Retrieve TX/RX pins swapping configuration. |
| [[LL_USART_GetTransferBitOrder]] | Return transfer bit order (either Less or Most Significant Bit First) |
| [[LL_USART_GetTransferDirection]] | Return enabled/disabled states of Transmitter and Receiver |
| [[LL_USART_GetWKUPType]] | Return event type for Wake UP Interrupt Flag (WUS[1:0] bits) |
| [[LL_USART_GetWakeUpMethod]] | Return Receiver Wake Up method from Mute mode |
| [[LL_USART_Init]] | Initialize USART registers according to the specified parameters in USART_InitStruct. |
| [[LL_USART_IsActiveFlag_ABR]] | Check if the USART Auto-Baud Rate Flag is set or not |
| [[LL_USART_IsActiveFlag_ABRE]] | Check if the USART Auto-Baud Rate Error Flag is set or not |
| [[LL_USART_IsActiveFlag_BUSY]] | Check if the USART Busy Flag is set or not |
| [[LL_USART_IsActiveFlag_CM]] | Check if the USART Character Match Flag is set or not |
| [[LL_USART_IsActiveFlag_CTS]] | Check if the USART CTS Flag is set or not |
| [[LL_USART_IsActiveFlag_EOB]] | Check if the USART End Of Block Flag is set or not |
| [[LL_USART_IsActiveFlag_FE]] | Check if the USART Framing Error Flag is set or not |
| [[LL_USART_IsActiveFlag_IDLE]] | Check if the USART IDLE line detected Flag is set or not |
| [[LL_USART_IsActiveFlag_LBD]] | Check if the USART LIN Break Detection Flag is set or not |
| [[LL_USART_IsActiveFlag_NE]] | Check if the USART Noise error detected Flag is set or not |
| [[LL_USART_IsActiveFlag_ORE]] | Check if the USART OverRun Error Flag is set or not |
| [[LL_USART_IsActiveFlag_PE]] | Check if the USART Parity Error Flag is set or not |
| [[LL_USART_IsActiveFlag_REACK]] | Check if the USART Receive Enable Acknowledge Flag is set or not |
| [[LL_USART_IsActiveFlag_RTO]] | Check if the USART Receiver Time Out Flag is set or not |
| [[LL_USART_IsActiveFlag_RWU]] | Check if the USART Receive Wake Up from mute mode Flag is set or not |
| [[LL_USART_IsActiveFlag_RXFF]] | Check if the USART RX FIFO Full Flag is set or not |
| [[LL_USART_IsActiveFlag_RXFT]] | Check if the USART RX FIFO Threshold Flag is set or not |
| [[LL_USART_IsActiveFlag_RXNE]] | Check if the USART Read Data Register Not Empty Flag is set or not |
| [[LL_USART_IsActiveFlag_RXNE_RXFNE]] | Check if the USART Read Data Register or USART RX FIFO Not Empty Flag is set or not |
| [[LL_USART_IsActiveFlag_SBK]] | Check if the USART Send Break Flag is set or not |
| [[LL_USART_IsActiveFlag_TC]] | Check if the USART Transmission Complete Flag is set or not |
| [[LL_USART_IsActiveFlag_TCBGT]] | Check if the Smartcard Transmission Complete Before Guard Time Flag is set or not |
| [[LL_USART_IsActiveFlag_TEACK]] | Check if the USART Transmit Enable Acknowledge Flag is set or not |
| [[LL_USART_IsActiveFlag_TXE]] | Check if the USART Transmit Data Register Empty Flag is set or not |
| [[LL_USART_IsActiveFlag_TXE_TXFNF]] | Check if the USART Transmit Data Register Empty or USART TX FIFO Not Full Flag is set or not |
| [[LL_USART_IsActiveFlag_TXFE]] | Check if the USART TX FIFO Empty Flag is set or not |
| [[LL_USART_IsActiveFlag_TXFT]] | Check if the USART TX FIFO Threshold Flag is set or not |
| [[LL_USART_IsActiveFlag_UDR]] | Check if the SPI Slave Underrun error flag is set or not |
| [[LL_USART_IsActiveFlag_WKUP]] | Check if the USART Wake Up from stop mode Flag is set or not |
| [[LL_USART_IsActiveFlag_nCTS]] | Check if the USART CTS interrupt Flag is set or not |
| [[LL_USART_IsClockEnabledInStopMode]] | Indicate if USART clock is enabled in STOP Mode |
| [[LL_USART_IsEnabled]] | Indicate if USART is enabled |
| [[LL_USART_IsEnabledAutoBaud]] | Indicate if Auto Baud-Rate Detection mechanism is enabled |
| [[LL_USART_IsEnabledDEMode]] | Indicate if Driver Enable (DE) Mode is enabled |
| [[LL_USART_IsEnabledDMADeactOnRxErr]] | Indicate if DMA Disabling on Reception Error is disabled |
| [[LL_USART_IsEnabledDMAReq_RX]] | Check if DMA Mode is enabled for reception |
| [[LL_USART_IsEnabledDMAReq_TX]] | Check if DMA Mode is enabled for transmission |
| [[LL_USART_IsEnabledFIFO]] | Indicate if FIFO Mode is enabled |
| [[LL_USART_IsEnabledHalfDuplex]] | Indicate if Single Wire Half-Duplex mode is enabled |
| [[LL_USART_IsEnabledIT_CM]] | Check if the USART Character Match Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_CTS]] | Check if the USART CTS Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_EOB]] | Check if the USART End Of Block Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_ERROR]] | Check if the USART Error Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_IDLE]] | Check if the USART IDLE Interrupt source is enabled or disabled. |
| [[LL_USART_IsEnabledIT_LBD]] | Check if the USART LIN Break Detection Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_PE]] | Check if the USART Parity Error Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_RTO]] | Check if the USART Receiver Timeout Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_RXFF]] | Check if the USART RX FIFO Full Interrupt is enabled or disabled |
| [[LL_USART_IsEnabledIT_RXFT]] | Check if USART RX FIFO Threshold Interrupt is enabled or disabled |
| [[LL_USART_IsEnabledIT_RXNE]] | Check if the USART RX Not Empty Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_RXNE_RXFNE]] | Check if the USART RX Not Empty and USART RX FIFO Not Empty Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_TC]] | Check if the USART Transmission Complete Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_TCBGT]] | Check if the Smartcard Transmission Complete Before Guard Time Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_TXE]] | Check if the USART TX Empty Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledIT_TXE_TXFNF]] | Check if the USART TX Empty and USART TX FIFO Not Full Interrupt is enabled or disabled |
| [[LL_USART_IsEnabledIT_TXFE]] | Check if the USART TX FIFO Empty Interrupt is enabled or disabled |
| [[LL_USART_IsEnabledIT_TXFT]] | Check if USART TX FIFO Threshold Interrupt is enabled or disabled |
| [[LL_USART_IsEnabledIT_WKUP]] | Check if the USART Wake Up from Stop Mode Interrupt is enabled or disabled. |
| [[LL_USART_IsEnabledInStopMode]] | Indicate if USART is enabled in STOP Mode (able to wake up MCU from Stop mode or not) |
| [[LL_USART_IsEnabledIrda]] | Indicate if IrDA mode is enabled |
| [[LL_USART_IsEnabledLIN]] | Indicate if LIN mode is enabled |
| [[LL_USART_IsEnabledMuteMode]] | Indicate if switch between Mute Mode and Active mode is allowed |
| [[LL_USART_IsEnabledOneBitSamp]] | Indicate if One bit sampling method is enabled |
| [[LL_USART_IsEnabledOverrunDetect]] | Indicate if Overrun detection is enabled |
| [[LL_USART_IsEnabledRxTimeout]] | Indicate if Receiver Timeout feature is enabled |
| [[LL_USART_IsEnabledSCLKOutput]] | Indicate if Clock output on SCLK pin is enabled |
| [[LL_USART_IsEnabledSPISlave]] | Indicate if SPI Synchronous Slave mode is enabled |
| [[LL_USART_IsEnabledSPISlaveSelect]] | Indicate if SPI Slave Selection depends on NSS input pin |
| [[LL_USART_IsEnabledSmartcard]] | Indicate if Smartcard mode is enabled |
| [[LL_USART_IsEnabledSmartcardNACK]] | Indicate if Smartcard NACK transmission is enabled |
| [[LL_USART_ReceiveData8]] | Read Receiver Data register (Receive Data value, 8 bits) |
| [[LL_USART_ReceiveData9]] | Read Receiver Data register (Receive Data value, 9 bits) |
| [[LL_USART_RequestAutoBaudRate]] | Request an Automatic Baud Rate measurement on next received data frame |
| [[LL_USART_RequestBreakSending]] | Request Break sending |
| [[LL_USART_RequestEnterMuteMode]] | Put USART in mute mode and set the RWU flag |
| [[LL_USART_RequestRxDataFlush]] | Request a Receive Data and FIFO flush Request a Receive Data flush |
| [[LL_USART_RequestTxDataFlush]] | Request a Transmit data and FIFO flush Request a Transmit data flush |
| [[LL_USART_SetAutoBaudRateMode]] | Set Auto Baud-Rate mode bits |
| [[LL_USART_SetBinaryDataLogic]] | Configure Binary data logic. |
| [[LL_USART_SetBlockLength]] | Set Block Length value in reception |
| [[LL_USART_SetClockPhase]] | Select the phase of the clock output on the SCLK pin in synchronous mode |
| [[LL_USART_SetClockPolarity]] | Select the polarity of the clock output on the SCLK pin in synchronous mode |
| [[LL_USART_SetDEAssertionTime]] | Set DEAT (Driver Enable Assertion Time), Time value expressed on 5 bits ([4:0] bits). |
| [[LL_USART_SetDEDeassertionTime]] | Set DEDT (Driver Enable De-Assertion Time), Time value expressed on 5 bits ([4:0] bits). |
| [[LL_USART_SetDESignalPolarity]] | Select Driver Enable Polarity |
| [[LL_USART_SetDataWidth]] | Set Word length (i.e. nb of data bits, excluding start and stop bits) |
| [[LL_USART_SetHWFlowCtrl]] | Configure HW Flow Control mode (both CTS and RTS) |
| [[LL_USART_SetIrdaPowerMode]] | Configure IrDA Power Mode (Normal or Low Power) |
| [[LL_USART_SetIrdaPrescaler]] | Set Irda prescaler value, used for dividing the USART clock source to achieve the Irda Low Power frequency (8 bits value) |
| [[LL_USART_SetLINBrkDetectionLen]] | Set LIN Break Detection Length |
| [[LL_USART_SetLastClkPulseOutput]] | Configure if Clock pulse of the last data bit is output to the SCLK pin or not |
| [[LL_USART_SetOverSampling]] | Set Oversampling to 8-bit or 16-bit mode |
| [[LL_USART_SetParity]] | Configure Parity (enabled/disabled and parity mode if enabled). |
| [[LL_USART_SetPrescaler]] | Configure Clock source prescaler for baudrate generator and oversampling |
| [[LL_USART_SetRXFIFOThreshold]] | Configure RX FIFO Threshold |
| [[LL_USART_SetRXPinLevel]] | Configure RX pin active level logic |
| [[LL_USART_SetRxTimeout]] | Set Receiver Time Out Value (expressed in nb of bits duration) |
| [[LL_USART_SetSmartcardAutoRetryCount]] | Set Smartcard Auto-Retry Count value (SCARCNT[2:0] bits) |
| [[LL_USART_SetSmartcardGuardTime]] | Set Smartcard Guard time value, expressed in nb of baud clocks periods (GT[7:0] bits : Guard time value) |
| [[LL_USART_SetSmartcardPrescaler]] | Set Smartcard prescaler value, used for dividing the USART clock source to provide the SMARTCARD Clock (5 bits value) |
| [[LL_USART_SetStopBitsLength]] | Set the length of the stop bits |
| [[LL_USART_SetTXFIFOThreshold]] | Configure TX FIFO Threshold |
| [[LL_USART_SetTXPinLevel]] | Configure TX pin active level logic |
| [[LL_USART_SetTXRXSwap]] | Configure TX/RX pins swapping setting. |
| [[LL_USART_SetTransferBitOrder]] | Configure transfer bit order (either Less or Most Significant Bit First) |
| [[LL_USART_SetTransferDirection]] | Configure simultaneously enabled/disabled states of Transmitter and Receiver |
| [[LL_USART_SetWKUPType]] | Select event type for Wake UP Interrupt Flag (WUS[1:0] bits) |
| [[LL_USART_SetWakeUpMethod]] | Set Receiver Wake Up method from Mute mode. |
| [[LL_USART_StructInit]] | Set each @ref LL_USART_InitTypeDef field to default value. |
| [[LL_USART_TransmitData8]] | Write in Transmitter Data Register (Transmit Data value, 8 bits) |
| [[LL_USART_TransmitData9]] | Write in Transmitter Data Register (Transmit Data value, 9 bits) |

## Related
- [[USART]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
