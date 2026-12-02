---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 342e3d0cec55
---
# LPUART1_CR3

**Control register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x008` |
| Address | LPUART1: `0x40008008` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPUART1->CR3` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23] | [[LPUART1_CR3.UCESM|UCESM]] | read-write | UCESM |
| [22] | [[LPUART1_CR3.WUFIE|WUFIE]] | read-write | Wakeup from Stop mode interrupt enable |
| [21:20] | [[LPUART1_CR3.WUS|WUS]] | read-write | Wakeup from Stop mode interrupt flag selection |
| [15] | [[LPUART1_CR3.DEP|DEP]] | read-write | Driver enable polarity selection |
| [14] | [[LPUART1_CR3.DEM|DEM]] | read-write | Driver enable mode |
| [13] | [[LPUART1_CR3.DDRE|DDRE]] | read-write | DMA Disable on Reception Error |
| [12] | [[LPUART1_CR3.OVRDIS|OVRDIS]] | read-write | Overrun Disable |
| [10] | [[LPUART1_CR3.CTSIE|CTSIE]] | read-write | CTS interrupt enable |
| [9] | [[LPUART1_CR3.CTSE|CTSE]] | read-write | CTS enable |
| [8] | [[LPUART1_CR3.RTSE|RTSE]] | read-write | RTS enable |
| [7] | [[LPUART1_CR3.DMAT|DMAT]] | read-write | DMA enable transmitter |
| [6] | [[LPUART1_CR3.DMAR|DMAR]] | read-write | DMA enable receiver |
| [3] | [[LPUART1_CR3.HDSEL|HDSEL]] | read-write | Half-duplex selection |
| [0] | [[LPUART1_CR3.EIE|EIE]] | read-write | Error interrupt enable |

## Driver functions that use it
[[LL_LPUART_ConfigFIFOsThreshold]], [[LL_LPUART_DisableCTSHWFlowCtrl]], [[LL_LPUART_DisableClockInStopMode]], [[LL_LPUART_DisableDEMode]], [[LL_LPUART_DisableDMADeactOnRxErr]], [[LL_LPUART_DisableDMAReq_RX]], [[LL_LPUART_DisableDMAReq_TX]], [[LL_LPUART_DisableHalfDuplex]], [[LL_LPUART_DisableIT_CTS]], [[LL_LPUART_DisableIT_ERROR]], [[LL_LPUART_DisableIT_RXFT]], [[LL_LPUART_DisableIT_TXFT]], [[LL_LPUART_DisableIT_WKUP]], [[LL_LPUART_DisableOverrunDetect]], [[LL_LPUART_DisableRTSHWFlowCtrl]], [[LL_LPUART_EnableCTSHWFlowCtrl]], [[LL_LPUART_EnableClockInStopMode]], [[LL_LPUART_EnableDEMode]], [[LL_LPUART_EnableDMADeactOnRxErr]], [[LL_LPUART_EnableDMAReq_RX]], [[LL_LPUART_EnableDMAReq_TX]], [[LL_LPUART_EnableHalfDuplex]], [[LL_LPUART_EnableIT_CTS]], [[LL_LPUART_EnableIT_ERROR]], [[LL_LPUART_EnableIT_RXFT]], [[LL_LPUART_EnableIT_TXFT]], [[LL_LPUART_EnableIT_WKUP]], [[LL_LPUART_EnableOverrunDetect]], [[LL_LPUART_EnableRTSHWFlowCtrl]], [[LL_LPUART_GetDESignalPolarity]], [[LL_LPUART_GetHWFlowCtrl]], [[LL_LPUART_GetRXFIFOThreshold]], [[LL_LPUART_GetTXFIFOThreshold]], [[LL_LPUART_GetWKUPType]], [[LL_LPUART_IsClockEnabledInStopMode]], [[LL_LPUART_IsEnabledDEMode]], [[LL_LPUART_IsEnabledDMADeactOnRxErr]], [[LL_LPUART_IsEnabledDMAReq_RX]], [[LL_LPUART_IsEnabledDMAReq_TX]], [[LL_LPUART_IsEnabledHalfDuplex]], [[LL_LPUART_IsEnabledIT_CTS]], [[LL_LPUART_IsEnabledIT_ERROR]], [[LL_LPUART_IsEnabledIT_RXFT]], [[LL_LPUART_IsEnabledIT_TXFT]], [[LL_LPUART_IsEnabledIT_WKUP]], [[LL_LPUART_IsEnabledOverrunDetect]], [[LL_LPUART_SetDESignalPolarity]], [[LL_LPUART_SetHWFlowCtrl]], [[LL_LPUART_SetRXFIFOThreshold]], [[LL_LPUART_SetTXFIFOThreshold]], [[LL_LPUART_SetWKUPType]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
