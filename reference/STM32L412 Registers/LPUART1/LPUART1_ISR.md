---
tags: [reference, register, stm32l412, usart]
status: stub
gen: c0df29474634
---
# LPUART1_ISR

**Interrupt & status register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x01C` |
| Address | LPUART1: `0x4000801C` |
| Reset value | `0x000000C0` |
| Access | read-only |
| In C (CMSIS) | `LPUART1->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22] | [[LPUART1_ISR.REACK|REACK]] | read-only | REACK |
| [21] | [[LPUART1_ISR.TEACK|TEACK]] | read-only | TEACK |
| [20] | [[LPUART1_ISR.WUF|WUF]] | read-only | WUF |
| [19] | [[LPUART1_ISR.RWU|RWU]] | read-only | RWU |
| [18] | [[LPUART1_ISR.SBKF|SBKF]] | read-only | SBKF |
| [17] | [[LPUART1_ISR.CMF|CMF]] | read-only | CMF |
| [16] | [[LPUART1_ISR.BUSY|BUSY]] | read-only | BUSY |
| [10] | [[LPUART1_ISR.CTS|CTS]] | read-only | CTS |
| [9] | [[LPUART1_ISR.CTSIF|CTSIF]] | read-only | CTSIF |
| [7] | [[LPUART1_ISR.TXE|TXE]] | read-only | TXE |
| [6] | [[LPUART1_ISR.TC|TC]] | read-only | TC |
| [5] | [[LPUART1_ISR.RXNE|RXNE]] | read-only | RXNE |
| [4] | [[LPUART1_ISR.IDLE|IDLE]] | read-only | IDLE |
| [3] | [[LPUART1_ISR.ORE|ORE]] | read-only | ORE |
| [2] | [[LPUART1_ISR.NF|NF]] | read-only | NF |
| [1] | [[LPUART1_ISR.FE|FE]] | read-only | FE |
| [0] | [[LPUART1_ISR.PE|PE]] | read-only | PE |

## Driver functions that use it
[[LL_LPUART_IsActiveFlag_BUSY]], [[LL_LPUART_IsActiveFlag_CM]], [[LL_LPUART_IsActiveFlag_CTS]], [[LL_LPUART_IsActiveFlag_FE]], [[LL_LPUART_IsActiveFlag_IDLE]], [[LL_LPUART_IsActiveFlag_NE]], [[LL_LPUART_IsActiveFlag_ORE]], [[LL_LPUART_IsActiveFlag_PE]], [[LL_LPUART_IsActiveFlag_REACK]], [[LL_LPUART_IsActiveFlag_RWU]], [[LL_LPUART_IsActiveFlag_RXFF]], [[LL_LPUART_IsActiveFlag_RXFT]], [[LL_LPUART_IsActiveFlag_RXNE]], [[LL_LPUART_IsActiveFlag_RXNE_RXFNE]], [[LL_LPUART_IsActiveFlag_SBK]], [[LL_LPUART_IsActiveFlag_TC]], [[LL_LPUART_IsActiveFlag_TEACK]], [[LL_LPUART_IsActiveFlag_TXE]], [[LL_LPUART_IsActiveFlag_TXE_TXFNF]], [[LL_LPUART_IsActiveFlag_TXFE]], [[LL_LPUART_IsActiveFlag_TXFT]], [[LL_LPUART_IsActiveFlag_WKUP]], [[LL_LPUART_IsActiveFlag_nCTS]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
