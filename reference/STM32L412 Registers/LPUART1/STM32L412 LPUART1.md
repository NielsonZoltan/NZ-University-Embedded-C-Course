---
tags: [reference, peripheral, stm32l412, usart]
status: stub
gen: d10d9108dabd
---
# STM32L412 LPUART1

**Universal synchronous asynchronous receiver transmitter** (LPUART1)

| | |
|---|---|
| Base address | `0x40008000` |
| Group | USART |
| Interrupts | [[LPTIM2_IRQn]] |
| In C (CMSIS) | `LPUART1->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[LPUART1_CR1|CR1]] | Control register 1 | `0x00000000` |
| `+0x004` | [[LPUART1_CR2|CR2]] | Control register 2 | `0x00000000` |
| `+0x008` | [[LPUART1_CR3|CR3]] | Control register 3 | `0x00000000` |
| `+0x00C` | [[LPUART1_BRR|BRR]] | Baud rate register | `0x00000000` |
| `+0x018` | [[LPUART1_RQR|RQR]] | Request register | `0x00000000` |
| `+0x01C` | [[LPUART1_ISR|ISR]] | Interrupt & status register | `0x000000C0` |
| `+0x020` | [[LPUART1_ICR|ICR]] | Interrupt flag clear register | `0x00000000` |
| `+0x024` | [[LPUART1_RDR|RDR]] | Receive data register | `0x00000000` |
| `+0x028` | [[LPUART1_TDR|TDR]] | Transmit data register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[UART]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
