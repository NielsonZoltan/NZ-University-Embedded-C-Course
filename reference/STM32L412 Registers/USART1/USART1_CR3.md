---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 5df7f7f06616
---
# USART1_CR3

**Control register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x008` |
| Address | USART1: `0x40013808` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART1->CR3` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [24] | [[USART1_CR3.TCBGTIE|TCBGTIE]] | read-write | Transmission complete before guard time interrupt enable |
| [23] | [[USART1_CR3.UCESM|UCESM]] | read-write | USART Clock Enable in Stop mode |
| [22] | [[USART1_CR3.WUFIE|WUFIE]] | read-write | Wakeup from Stop mode interrupt enable |
| [21:20] | [[USART1_CR3.WUS|WUS]] | read-write | Wakeup from Stop mode interrupt flag selection |
| [19:17] | [[USART1_CR3.SCARCNT|SCARCNT]] | read-write | Smartcard auto-retry count |
| [15] | [[USART1_CR3.DEP|DEP]] | read-write | Driver enable polarity selection |
| [14] | [[USART1_CR3.DEM|DEM]] | read-write | Driver enable mode |
| [13] | [[USART1_CR3.DDRE|DDRE]] | read-write | DMA Disable on Reception Error |
| [12] | [[USART1_CR3.OVRDIS|OVRDIS]] | read-write | Overrun Disable |
| [11] | [[USART1_CR3.ONEBIT|ONEBIT]] | read-write | One sample bit method enable |
| [10] | [[USART1_CR3.CTSIE|CTSIE]] | read-write | CTS interrupt enable |
| [9] | [[USART1_CR3.CTSE|CTSE]] | read-write | CTS enable |
| [8] | [[USART1_CR3.RTSE|RTSE]] | read-write | RTS enable |
| [7] | [[USART1_CR3.DMAT|DMAT]] | read-write | DMA enable transmitter |
| [6] | [[USART1_CR3.DMAR|DMAR]] | read-write | DMA enable receiver |
| [5] | [[USART1_CR3.SCEN|SCEN]] | read-write | Smartcard mode enable |
| [4] | [[USART1_CR3.NACK|NACK]] | read-write | Smartcard NACK enable |
| [3] | [[USART1_CR3.HDSEL|HDSEL]] | read-write | Half-duplex selection |
| [2] | [[USART1_CR3.IRLP|IRLP]] | read-write | Ir low-power |
| [1] | [[USART1_CR3.IREN|IREN]] | read-write | Ir mode enable |
| [0] | [[USART1_CR3.EIE|EIE]] | read-write | Error interrupt enable |

## Driver functions that use it
[[LL_USART_ConfigAsyncMode]], [[LL_USART_ConfigFIFOsThreshold]], [[LL_USART_ConfigHalfDuplexMode]], [[LL_USART_ConfigIrdaMode]], [[LL_USART_ConfigLINMode]], [[LL_USART_ConfigMultiProcessMode]], [[LL_USART_ConfigSmartcardMode]], [[LL_USART_ConfigSyncMode]], [[LL_USART_DisableCTSHWFlowCtrl]], [[LL_USART_DisableClockInStopMode]], [[LL_USART_DisableDEMode]], [[LL_USART_DisableDMADeactOnRxErr]], [[LL_USART_DisableDMAReq_RX]], [[LL_USART_DisableDMAReq_TX]], [[LL_USART_DisableHalfDuplex]], [[LL_USART_DisableIT_CTS]], [[LL_USART_DisableIT_ERROR]], [[LL_USART_DisableIT_RXFT]], [[LL_USART_DisableIT_TCBGT]], [[LL_USART_DisableIT_TXFT]], [[LL_USART_DisableIT_WKUP]], [[LL_USART_DisableIrda]], [[LL_USART_DisableOneBitSamp]], [[LL_USART_DisableOverrunDetect]], [[LL_USART_DisableRTSHWFlowCtrl]], [[LL_USART_DisableSmartcard]], [[LL_USART_DisableSmartcardNACK]], [[LL_USART_EnableCTSHWFlowCtrl]], [[LL_USART_EnableClockInStopMode]], [[LL_USART_EnableDEMode]], [[LL_USART_EnableDMADeactOnRxErr]], [[LL_USART_EnableDMAReq_RX]], [[LL_USART_EnableDMAReq_TX]], [[LL_USART_EnableHalfDuplex]], [[LL_USART_EnableIT_CTS]], [[LL_USART_EnableIT_ERROR]], [[LL_USART_EnableIT_RXFT]], [[LL_USART_EnableIT_TCBGT]], [[LL_USART_EnableIT_TXFT]], [[LL_USART_EnableIT_WKUP]], [[LL_USART_EnableIrda]], [[LL_USART_EnableOneBitSamp]], [[LL_USART_EnableOverrunDetect]], [[LL_USART_EnableRTSHWFlowCtrl]], [[LL_USART_EnableSmartcard]], [[LL_USART_EnableSmartcardNACK]], [[LL_USART_GetDESignalPolarity]], [[LL_USART_GetHWFlowCtrl]], [[LL_USART_GetIrdaPowerMode]], [[LL_USART_GetRXFIFOThreshold]], [[LL_USART_GetSmartcardAutoRetryCount]], [[LL_USART_GetTXFIFOThreshold]], [[LL_USART_GetWKUPType]], [[LL_USART_IsClockEnabledInStopMode]], [[LL_USART_IsEnabledDEMode]], [[LL_USART_IsEnabledDMADeactOnRxErr]], [[LL_USART_IsEnabledDMAReq_RX]], [[LL_USART_IsEnabledDMAReq_TX]], [[LL_USART_IsEnabledHalfDuplex]], [[LL_USART_IsEnabledIT_CTS]], [[LL_USART_IsEnabledIT_ERROR]], [[LL_USART_IsEnabledIT_RXFT]], [[LL_USART_IsEnabledIT_TCBGT]], [[LL_USART_IsEnabledIT_TXFT]], [[LL_USART_IsEnabledIT_WKUP]], [[LL_USART_IsEnabledIrda]], [[LL_USART_IsEnabledOneBitSamp]], [[LL_USART_IsEnabledOverrunDetect]], [[LL_USART_IsEnabledSmartcard]], [[LL_USART_IsEnabledSmartcardNACK]], [[LL_USART_SetDESignalPolarity]], [[LL_USART_SetHWFlowCtrl]], [[LL_USART_SetIrdaPowerMode]], [[LL_USART_SetRXFIFOThreshold]], [[LL_USART_SetSmartcardAutoRetryCount]], [[LL_USART_SetTXFIFOThreshold]], [[LL_USART_SetWKUPType]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
