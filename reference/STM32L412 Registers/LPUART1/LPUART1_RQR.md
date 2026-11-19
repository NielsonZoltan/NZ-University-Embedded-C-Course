---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 4da14a0255f4
---
# LPUART1_RQR

**Request register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x018` |
| Address | LPUART1: `0x40008018` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `LPUART1->RQR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [3] | [[LPUART1_RQR.RXFRQ|RXFRQ]] | write-only | Receive data flush request |
| [2] | [[LPUART1_RQR.MMRQ|MMRQ]] | write-only | Mute mode request |
| [1] | [[LPUART1_RQR.SBKRQ|SBKRQ]] | write-only | Send break request |

## Driver functions that use it
[[LL_LPUART_RequestBreakSending]], [[LL_LPUART_RequestEnterMuteMode]], [[LL_LPUART_RequestRxDataFlush]], [[LL_LPUART_RequestTxDataFlush]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
