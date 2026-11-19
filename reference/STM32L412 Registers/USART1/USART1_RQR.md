---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 2b19442fd3ec
---
# USART1_RQR

**Request register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x018` |
| Address | USART1: `0x40013818` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `USART1->RQR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [4] | [[USART1_RQR.TXFRQ|TXFRQ]] | write-only | Transmit data flush request |
| [3] | [[USART1_RQR.RXFRQ|RXFRQ]] | write-only | Receive data flush request |
| [2] | [[USART1_RQR.MMRQ|MMRQ]] | write-only | Mute mode request |
| [1] | [[USART1_RQR.SBKRQ|SBKRQ]] | write-only | Send break request |
| [0] | [[USART1_RQR.ABRRQ|ABRRQ]] | write-only | Auto baud rate request |

## Driver functions that use it
[[LL_USART_RequestAutoBaudRate]], [[LL_USART_RequestBreakSending]], [[LL_USART_RequestEnterMuteMode]], [[LL_USART_RequestRxDataFlush]], [[LL_USART_RequestTxDataFlush]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
