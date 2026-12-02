---
tags: [reference, register, stm32l412, usart]
status: stub
gen: e290d0f32e84
---
# USART1_ISR

**Interrupt & status register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x01C` |
| Address | USART1: `0x4001381C` |
| Reset value | `0x020000C0` |
| Access | read-only |
| In C (CMSIS) | `USART1->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [25] | [[USART1_ISR.TCBGT|TCBGT]] | read-only | Transmission complete before guard time completion |
| [22] | [[USART1_ISR.REACK|REACK]] | read-only | REACK |
| [21] | [[USART1_ISR.TEACK|TEACK]] | read-only | TEACK |
| [20] | [[USART1_ISR.WUF|WUF]] | read-only | WUF |
| [19] | [[USART1_ISR.RWU|RWU]] | read-only | RWU |
| [18] | [[USART1_ISR.SBKF|SBKF]] | read-only | SBKF |
| [17] | [[USART1_ISR.CMF|CMF]] | read-only | CMF |
| [16] | [[USART1_ISR.BUSY|BUSY]] | read-only | BUSY |
| [15] | [[USART1_ISR.ABRF|ABRF]] | read-only | ABRF |
| [14] | [[USART1_ISR.ABRE|ABRE]] | read-only | ABRE |
| [12] | [[USART1_ISR.EOBF|EOBF]] | read-only | EOBF |
| [11] | [[USART1_ISR.RTOF|RTOF]] | read-only | RTOF |
| [10] | [[USART1_ISR.CTS|CTS]] | read-only | CTS |
| [9] | [[USART1_ISR.CTSIF|CTSIF]] | read-only | CTSIF |
| [8] | [[USART1_ISR.LBDF|LBDF]] | read-only | LBDF |
| [7] | [[USART1_ISR.TXE|TXE]] | read-only | TXE |
| [6] | [[USART1_ISR.TC|TC]] | read-only | TC |
| [5] | [[USART1_ISR.RXNE|RXNE]] | read-only | RXNE |
| [4] | [[USART1_ISR.IDLE|IDLE]] | read-only | IDLE |
| [3] | [[USART1_ISR.ORE|ORE]] | read-only | ORE |
| [2] | [[USART1_ISR.NF|NF]] | read-only | NF |
| [1] | [[USART1_ISR.FE|FE]] | read-only | FE |
| [0] | [[USART1_ISR.PE|PE]] | read-only | PE |

## Driver functions that use it
[[LL_USART_IsActiveFlag_ABR]], [[LL_USART_IsActiveFlag_ABRE]], [[LL_USART_IsActiveFlag_BUSY]], [[LL_USART_IsActiveFlag_CM]], [[LL_USART_IsActiveFlag_CTS]], [[LL_USART_IsActiveFlag_EOB]], [[LL_USART_IsActiveFlag_FE]], [[LL_USART_IsActiveFlag_IDLE]], [[LL_USART_IsActiveFlag_LBD]], [[LL_USART_IsActiveFlag_NE]], [[LL_USART_IsActiveFlag_ORE]], [[LL_USART_IsActiveFlag_PE]], [[LL_USART_IsActiveFlag_REACK]], [[LL_USART_IsActiveFlag_RTO]], [[LL_USART_IsActiveFlag_RWU]], [[LL_USART_IsActiveFlag_RXFF]], [[LL_USART_IsActiveFlag_RXFT]], [[LL_USART_IsActiveFlag_RXNE]], [[LL_USART_IsActiveFlag_RXNE_RXFNE]], [[LL_USART_IsActiveFlag_SBK]], [[LL_USART_IsActiveFlag_TC]], [[LL_USART_IsActiveFlag_TCBGT]], [[LL_USART_IsActiveFlag_TEACK]], [[LL_USART_IsActiveFlag_TXE]], [[LL_USART_IsActiveFlag_TXE_TXFNF]], [[LL_USART_IsActiveFlag_TXFE]], [[LL_USART_IsActiveFlag_TXFT]], [[LL_USART_IsActiveFlag_UDR]], [[LL_USART_IsActiveFlag_WKUP]], [[LL_USART_IsActiveFlag_nCTS]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
