---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 3081d7473b18
---
# USART2_CR3

**Control register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x008` |
| Address | USART2: `0x40004408`, USART3: `0x40004808` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART2->CR3` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [24] | [[USART2_CR3.TCBGTIE|TCBGTIE]] | read-write | Transmission complete before guard time interrupt enable |
| [23] | [[USART2_CR3.UCESM|UCESM]] | read-write | USART Clock Enable in Stop mode |
| [22] | [[USART2_CR3.WUFIE|WUFIE]] | read-write | Wakeup from Stop mode interrupt enable |
| [21:20] | [[USART2_CR3.WUS|WUS]] | read-write | Wakeup from Stop mode interrupt flag selection |
| [19:17] | [[USART2_CR3.SCARCNT|SCARCNT]] | read-write | Smartcard auto-retry count |
| [15] | [[USART2_CR3.DEP|DEP]] | read-write | Driver enable polarity selection |
| [14] | [[USART2_CR3.DEM|DEM]] | read-write | Driver enable mode |
| [13] | [[USART2_CR3.DDRE|DDRE]] | read-write | DMA Disable on Reception Error |
| [12] | [[USART2_CR3.OVRDIS|OVRDIS]] | read-write | Overrun Disable |
| [11] | [[USART2_CR3.ONEBIT|ONEBIT]] | read-write | One sample bit method enable |
| [10] | [[USART2_CR3.CTSIE|CTSIE]] | read-write | CTS interrupt enable |
| [9] | [[USART2_CR3.CTSE|CTSE]] | read-write | CTS enable |
| [8] | [[USART2_CR3.RTSE|RTSE]] | read-write | RTS enable |
| [7] | [[USART2_CR3.DMAT|DMAT]] | read-write | DMA enable transmitter |
| [6] | [[USART2_CR3.DMAR|DMAR]] | read-write | DMA enable receiver |
| [5] | [[USART2_CR3.SCEN|SCEN]] | read-write | Smartcard mode enable |
| [4] | [[USART2_CR3.NACK|NACK]] | read-write | Smartcard NACK enable |
| [3] | [[USART2_CR3.HDSEL|HDSEL]] | read-write | Half-duplex selection |
| [2] | [[USART2_CR3.IRLP|IRLP]] | read-write | Ir low-power |
| [1] | [[USART2_CR3.IREN|IREN]] | read-write | Ir mode enable |
| [0] | [[USART2_CR3.EIE|EIE]] | read-write | Error interrupt enable |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
