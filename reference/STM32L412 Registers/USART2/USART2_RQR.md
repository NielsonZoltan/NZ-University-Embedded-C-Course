---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 1e33ff7e168a
---
# USART2_RQR

**Request register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x018` |
| Address | USART2: `0x40004418`, USART3: `0x40004818` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `USART2->RQR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [4] | [[USART2_RQR.TXFRQ|TXFRQ]] | write-only | Transmit data flush request |
| [3] | [[USART2_RQR.RXFRQ|RXFRQ]] | write-only | Receive data flush request |
| [2] | [[USART2_RQR.MMRQ|MMRQ]] | write-only | Mute mode request |
| [1] | [[USART2_RQR.SBKRQ|SBKRQ]] | write-only | Send break request |
| [0] | [[USART2_RQR.ABRRQ|ABRRQ]] | write-only | Auto baud rate request |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
