---
tags: [reference, register, stm32l412, usart]
status: stub
gen: aa45b5fb5762
---
# USART2_CR2

**Control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x004` |
| Address | USART2: `0x40004404`, USART3: `0x40004804` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART2->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[USART2_CR2.ADD4_7|ADD4_7]] | read-write | Address of the USART node |
| [27:24] | [[USART2_CR2.ADD0_3|ADD0_3]] | read-write | Address of the USART node |
| [23] | [[USART2_CR2.RTOEN|RTOEN]] | read-write | Receiver timeout enable |
| [22] | [[USART2_CR2.ABRMOD1|ABRMOD1]] | read-write | Auto baud rate mode |
| [21] | [[USART2_CR2.ABRMOD0|ABRMOD0]] | read-write | ABRMOD0 |
| [20] | [[USART2_CR2.ABREN|ABREN]] | read-write | Auto baud rate enable |
| [19] | [[USART2_CR2.MSBFIRST|MSBFIRST]] | read-write | Most significant bit first |
| [18] | [[USART2_CR2.TAINV|TAINV]] | read-write | Binary data inversion |
| [17] | [[USART2_CR2.TXINV|TXINV]] | read-write | TX pin active level inversion |
| [16] | [[USART2_CR2.RXINV|RXINV]] | read-write | RX pin active level inversion |
| [15] | [[USART2_CR2.SWAP|SWAP]] | read-write | Swap TX/RX pins |
| [14] | [[USART2_CR2.LINEN|LINEN]] | read-write | LIN mode enable |
| [13:12] | [[USART2_CR2.STOP|STOP]] | read-write | STOP bits |
| [11] | [[USART2_CR2.CLKEN|CLKEN]] | read-write | Clock enable |
| [10] | [[USART2_CR2.CPOL|CPOL]] | read-write | Clock polarity |
| [9] | [[USART2_CR2.CPHA|CPHA]] | read-write | Clock phase |
| [8] | [[USART2_CR2.LBCL|LBCL]] | read-write | Last bit clock pulse |
| [6] | [[USART2_CR2.LBDIE|LBDIE]] | read-write | LIN break detection interrupt enable |
| [5] | [[USART2_CR2.LBDL|LBDL]] | read-write | LIN break detection length |
| [4] | [[USART2_CR2.ADDM7|ADDM7]] | read-write | 7-bit Address Detection/4-bit Address Detection |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
