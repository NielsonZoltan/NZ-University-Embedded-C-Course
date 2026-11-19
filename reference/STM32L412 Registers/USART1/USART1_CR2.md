---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 77b1d9c0a9ca
---
# USART1_CR2

**Control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x004` |
| Address | USART1: `0x40013804` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART1->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[USART1_CR2.ADD4_7|ADD4_7]] | read-write | Address of the USART node |
| [27:24] | [[USART1_CR2.ADD0_3|ADD0_3]] | read-write | Address of the USART node |
| [23] | [[USART1_CR2.RTOEN|RTOEN]] | read-write | Receiver timeout enable |
| [22] | [[USART1_CR2.ABRMOD1|ABRMOD1]] | read-write | Auto baud rate mode |
| [21] | [[USART1_CR2.ABRMOD0|ABRMOD0]] | read-write | ABRMOD0 |
| [20] | [[USART1_CR2.ABREN|ABREN]] | read-write | Auto baud rate enable |
| [19] | [[USART1_CR2.MSBFIRST|MSBFIRST]] | read-write | Most significant bit first |
| [18] | [[USART1_CR2.TAINV|TAINV]] | read-write | Binary data inversion |
| [17] | [[USART1_CR2.TXINV|TXINV]] | read-write | TX pin active level inversion |
| [16] | [[USART1_CR2.RXINV|RXINV]] | read-write | RX pin active level inversion |
| [15] | [[USART1_CR2.SWAP|SWAP]] | read-write | Swap TX/RX pins |
| [14] | [[USART1_CR2.LINEN|LINEN]] | read-write | LIN mode enable |
| [13:12] | [[USART1_CR2.STOP|STOP]] | read-write | STOP bits |
| [11] | [[USART1_CR2.CLKEN|CLKEN]] | read-write | Clock enable |
| [10] | [[USART1_CR2.CPOL|CPOL]] | read-write | Clock polarity |
| [9] | [[USART1_CR2.CPHA|CPHA]] | read-write | Clock phase |
| [8] | [[USART1_CR2.LBCL|LBCL]] | read-write | Last bit clock pulse |
| [6] | [[USART1_CR2.LBDIE|LBDIE]] | read-write | LIN break detection interrupt enable |
| [5] | [[USART1_CR2.LBDL|LBDL]] | read-write | LIN break detection length |
| [4] | [[USART1_CR2.ADDM7|ADDM7]] | read-write | 7-bit Address Detection/4-bit Address Detection |

## Driver functions that use it
[[LL_USART_ConfigCharacter]], [[LL_USART_ConfigClock]], [[LL_USART_ConfigNodeAddress]], [[LL_USART_DisableAutoBaudRate]], [[LL_USART_DisableIT_LBD]], [[LL_USART_DisableLIN]], [[LL_USART_DisableRxTimeout]], [[LL_USART_DisableSCLKOutput]], [[LL_USART_DisableSPISlave]], [[LL_USART_DisableSPISlaveSelect]], [[LL_USART_EnableAutoBaudRate]], [[LL_USART_EnableIT_LBD]], [[LL_USART_EnableLIN]], [[LL_USART_EnableRxTimeout]], [[LL_USART_EnableSCLKOutput]], [[LL_USART_EnableSPISlave]], [[LL_USART_EnableSPISlaveSelect]], [[LL_USART_GetAutoBaudRateMode]], [[LL_USART_GetBinaryDataLogic]], [[LL_USART_GetClockPhase]], [[LL_USART_GetClockPolarity]], [[LL_USART_GetLINBrkDetectionLen]], [[LL_USART_GetLastClkPulseOutput]], [[LL_USART_GetNodeAddress]], [[LL_USART_GetNodeAddressLen]], [[LL_USART_GetRXPinLevel]], [[LL_USART_GetStopBitsLength]], [[LL_USART_GetTXPinLevel]], [[LL_USART_GetTXRXSwap]], [[LL_USART_GetTransferBitOrder]], [[LL_USART_IsEnabledAutoBaud]], [[LL_USART_IsEnabledIT_LBD]], [[LL_USART_IsEnabledLIN]], [[LL_USART_IsEnabledRxTimeout]], [[LL_USART_IsEnabledSCLKOutput]], [[LL_USART_IsEnabledSPISlave]], [[LL_USART_IsEnabledSPISlaveSelect]], [[LL_USART_SetAutoBaudRateMode]], [[LL_USART_SetBinaryDataLogic]], [[LL_USART_SetClockPhase]], [[LL_USART_SetClockPolarity]], [[LL_USART_SetLINBrkDetectionLen]], [[LL_USART_SetLastClkPulseOutput]], [[LL_USART_SetRXPinLevel]], [[LL_USART_SetStopBitsLength]], [[LL_USART_SetTXPinLevel]], [[LL_USART_SetTXRXSwap]], [[LL_USART_SetTransferBitOrder]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
