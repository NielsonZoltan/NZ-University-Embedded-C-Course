---
tags: [reference, peripheral, stm32l412, usart]
status: stub
gen: 26ce6b79bb91
---
# STM32L412 USART3

**Universal synchronous asynchronous receiver transmitter** (USART3)

| | |
|---|---|
| Base address | `0x40004800` |
| Group | USART |
| Same registers as | [[STM32L412 USART2|USART2]] |
| In C (CMSIS) | `USART3->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[USART2_CR1|CR1]] | Control register 1 | `0x00000000` |
| `+0x004` | [[USART2_CR2|CR2]] | Control register 2 | `0x00000000` |
| `+0x008` | [[USART2_CR3|CR3]] | Control register 3 | `0x00000000` |
| `+0x00C` | [[USART2_BRR|BRR]] | Baud rate register | `0x00000000` |
| `+0x010` | [[USART2_GTPR|GTPR]] | Guard time and prescaler register | `0x00000000` |
| `+0x014` | [[USART2_RTOR|RTOR]] | Receiver timeout register | `0x00000000` |
| `+0x018` | [[USART2_RQR|RQR]] | Request register | `0x00000000` |
| `+0x01C` | [[USART2_ISR|ISR]] | Interrupt & status register | `0x020000C0` |
| `+0x020` | [[USART2_ICR|ICR]] | Interrupt flag clear register | `0x00000000` |
| `+0x024` | [[USART2_RDR|RDR]] | Receive data register | `0x00000000` |
| `+0x028` | [[USART2_TDR|TDR]] | Transmit data register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[UART]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
