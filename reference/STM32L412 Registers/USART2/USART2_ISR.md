---
tags: [reference, register, stm32l412, usart]
status: stub
gen: fcb62ab90d01
---
# USART2_ISR

**Interrupt & status register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x01C` |
| Address | USART2: `0x4000441C`, USART3: `0x4000481C` |
| Reset value | `0x020000C0` |
| Access | read-only |
| In C (CMSIS) | `USART2->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [25] | [[USART2_ISR.TCBGT|TCBGT]] | read-only | Transmission complete before guard time completion |
| [22] | [[USART2_ISR.REACK|REACK]] | read-only | REACK |
| [21] | [[USART2_ISR.TEACK|TEACK]] | read-only | TEACK |
| [20] | [[USART2_ISR.WUF|WUF]] | read-only | WUF |
| [19] | [[USART2_ISR.RWU|RWU]] | read-only | RWU |
| [18] | [[USART2_ISR.SBKF|SBKF]] | read-only | SBKF |
| [17] | [[USART2_ISR.CMF|CMF]] | read-only | CMF |
| [16] | [[USART2_ISR.BUSY|BUSY]] | read-only | BUSY |
| [15] | [[USART2_ISR.ABRF|ABRF]] | read-only | ABRF |
| [14] | [[USART2_ISR.ABRE|ABRE]] | read-only | ABRE |
| [12] | [[USART2_ISR.EOBF|EOBF]] | read-only | EOBF |
| [11] | [[USART2_ISR.RTOF|RTOF]] | read-only | RTOF |
| [10] | [[USART2_ISR.CTS|CTS]] | read-only | CTS |
| [9] | [[USART2_ISR.CTSIF|CTSIF]] | read-only | CTSIF |
| [8] | [[USART2_ISR.LBDF|LBDF]] | read-only | LBDF |
| [7] | [[USART2_ISR.TXE|TXE]] | read-only | TXE |
| [6] | [[USART2_ISR.TC|TC]] | read-only | TC |
| [5] | [[USART2_ISR.RXNE|RXNE]] | read-only | RXNE |
| [4] | [[USART2_ISR.IDLE|IDLE]] | read-only | IDLE |
| [3] | [[USART2_ISR.ORE|ORE]] | read-only | ORE |
| [2] | [[USART2_ISR.NF|NF]] | read-only | NF |
| [1] | [[USART2_ISR.FE|FE]] | read-only | FE |
| [0] | [[USART2_ISR.PE|PE]] | read-only | PE |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
