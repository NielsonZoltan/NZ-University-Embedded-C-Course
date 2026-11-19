---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 699a1406ce9d
---
# LPUART1_CR2

**Control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x004` |
| Address | LPUART1: `0x40008004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPUART1->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[LPUART1_CR2.ADD4_7|ADD4_7]] | read-write | Address of the USART node |
| [27:24] | [[LPUART1_CR2.ADD0_3|ADD0_3]] | read-write | Address of the USART node |
| [19] | [[LPUART1_CR2.MSBFIRST|MSBFIRST]] | read-write | Most significant bit first |
| [18] | [[LPUART1_CR2.TAINV|TAINV]] | read-write | Binary data inversion |
| [17] | [[LPUART1_CR2.TXINV|TXINV]] | read-write | TX pin active level inversion |
| [16] | [[LPUART1_CR2.RXINV|RXINV]] | read-write | RX pin active level inversion |
| [15] | [[LPUART1_CR2.SWAP|SWAP]] | read-write | Swap TX/RX pins |
| [13:12] | [[LPUART1_CR2.STOP|STOP]] | read-write | STOP bits |
| [4] | [[LPUART1_CR2.ADDM7|ADDM7]] | read-write | 7-bit Address Detection/4-bit Address Detection |

## Driver functions that use it
[[LL_LPUART_ConfigCharacter]], [[LL_LPUART_ConfigNodeAddress]], [[LL_LPUART_GetBinaryDataLogic]], [[LL_LPUART_GetNodeAddress]], [[LL_LPUART_GetNodeAddressLen]], [[LL_LPUART_GetRXPinLevel]], [[LL_LPUART_GetStopBitsLength]], [[LL_LPUART_GetTXPinLevel]], [[LL_LPUART_GetTXRXSwap]], [[LL_LPUART_GetTransferBitOrder]], [[LL_LPUART_SetBinaryDataLogic]], [[LL_LPUART_SetRXPinLevel]], [[LL_LPUART_SetStopBitsLength]], [[LL_LPUART_SetTXPinLevel]], [[LL_LPUART_SetTXRXSwap]], [[LL_LPUART_SetTransferBitOrder]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
