---
tags: [reference, register, stm32l412, usart]
status: stub
gen: b0d8b111e4b1
---
# USART2_CR1

**Control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x000` |
| Address | USART2: `0x40004400`, USART3: `0x40004800` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART2->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [28] | [[USART2_CR1.M1|M1]] | read-write | Word length |
| [27] | [[USART2_CR1.EOBIE|EOBIE]] | read-write | End of Block interrupt enable |
| [26] | [[USART2_CR1.RTOIE|RTOIE]] | read-write | Receiver timeout interrupt enable |
| [25] | [[USART2_CR1.DEAT4|DEAT4]] | read-write | Driver Enable assertion time |
| [24] | [[USART2_CR1.DEAT3|DEAT3]] | read-write | DEAT3 |
| [23] | [[USART2_CR1.DEAT2|DEAT2]] | read-write | DEAT2 |
| [22] | [[USART2_CR1.DEAT1|DEAT1]] | read-write | DEAT1 |
| [21] | [[USART2_CR1.DEAT0|DEAT0]] | read-write | DEAT0 |
| [20] | [[USART2_CR1.DEDT4|DEDT4]] | read-write | Driver Enable de-assertion time |
| [19] | [[USART2_CR1.DEDT3|DEDT3]] | read-write | DEDT3 |
| [18] | [[USART2_CR1.DEDT2|DEDT2]] | read-write | DEDT2 |
| [17] | [[USART2_CR1.DEDT1|DEDT1]] | read-write | DEDT1 |
| [16] | [[USART2_CR1.DEDT0|DEDT0]] | read-write | DEDT0 |
| [15] | [[USART2_CR1.OVER8|OVER8]] | read-write | Oversampling mode |
| [14] | [[USART2_CR1.CMIE|CMIE]] | read-write | Character match interrupt enable |
| [13] | [[USART2_CR1.MME|MME]] | read-write | Mute mode enable |
| [12] | [[USART2_CR1.M0|M0]] | read-write | Word length |
| [11] | [[USART2_CR1.WAKE|WAKE]] | read-write | Receiver wakeup method |
| [10] | [[USART2_CR1.PCE|PCE]] | read-write | Parity control enable |
| [9] | [[USART2_CR1.PS|PS]] | read-write | Parity selection |
| [8] | [[USART2_CR1.PEIE|PEIE]] | read-write | PE interrupt enable |
| [7] | [[USART2_CR1.TXEIE|TXEIE]] | read-write | interrupt enable |
| [6] | [[USART2_CR1.TCIE|TCIE]] | read-write | Transmission complete interrupt enable |
| [5] | [[USART2_CR1.RXNEIE|RXNEIE]] | read-write | RXNE interrupt enable |
| [4] | [[USART2_CR1.IDLEIE|IDLEIE]] | read-write | IDLE interrupt enable |
| [3] | [[USART2_CR1.TE|TE]] | read-write | Transmitter enable |
| [2] | [[USART2_CR1.RE|RE]] | read-write | Receiver enable |
| [1] | [[USART2_CR1.UESM|UESM]] | read-write | USART enable in Stop mode |
| [0] | [[USART2_CR1.UE|UE]] | read-write | USART enable |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
