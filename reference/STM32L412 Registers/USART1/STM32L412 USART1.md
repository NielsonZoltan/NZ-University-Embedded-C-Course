---
tags: [reference, peripheral, stm32l412, usart]
status: stub
gen: bc821d5aec6e
---
# STM32L412 USART1

**Universal synchronous asynchronous receiver transmitter** (USART1)

| | |
|---|---|
| Base address | `0x40013800` |
| Group | USART |
| Interrupts | [[USART1_IRQn]] |
| In C (CMSIS) | `USART1->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[USART1_CR1|CR1]] | Control register 1 | `0x00000000` |
| `+0x004` | [[USART1_CR2|CR2]] | Control register 2 | `0x00000000` |
| `+0x008` | [[USART1_CR3|CR3]] | Control register 3 | `0x00000000` |
| `+0x00C` | [[USART1_BRR|BRR]] | Baud rate register | `0x00000000` |
| `+0x010` | [[USART1_GTPR|GTPR]] | Guard time and prescaler register | `0x00000000` |
| `+0x014` | [[USART1_RTOR|RTOR]] | Receiver timeout register | `0x00000000` |
| `+0x018` | [[USART1_RQR|RQR]] | Request register | `0x00000000` |
| `+0x01C` | [[USART1_ISR|ISR]] | Interrupt & status register | `0x020000C0` |
| `+0x020` | [[USART1_ICR|ICR]] | Interrupt flag clear register | `0x00000000` |
| `+0x024` | [[USART1_RDR|RDR]] | Receive data register | `0x00000000` |
| `+0x028` | [[USART1_TDR|TDR]] | Transmit data register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[UART]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
