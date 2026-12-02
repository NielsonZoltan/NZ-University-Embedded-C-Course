---
tags: [reference, register, stm32l412, usart]
status: stub
gen: e398e1482f7c
---
# LPUART1_ICR

**Interrupt flag clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x020` |
| Address | LPUART1: `0x40008020` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `LPUART1->ICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [20] | [[LPUART1_ICR.WUCF|WUCF]] | write-only | Wakeup from Stop mode clear flag |
| [17] | [[LPUART1_ICR.CMCF|CMCF]] | write-only | Character match clear flag |
| [9] | [[LPUART1_ICR.CTSCF|CTSCF]] | write-only | CTS clear flag |
| [6] | [[LPUART1_ICR.TCCF|TCCF]] | write-only | Transmission complete clear flag |
| [4] | [[LPUART1_ICR.IDLECF|IDLECF]] | write-only | Idle line detected clear flag |
| [3] | [[LPUART1_ICR.ORECF|ORECF]] | write-only | Overrun error clear flag |
| [2] | [[LPUART1_ICR.NCF|NCF]] | write-only | Noise detected clear flag |
| [1] | [[LPUART1_ICR.FECF|FECF]] | write-only | Framing error clear flag |
| [0] | [[LPUART1_ICR.PECF|PECF]] | write-only | Parity error clear flag |

## Driver functions that use it
[[LL_LPUART_ClearFlag_CM]], [[LL_LPUART_ClearFlag_FE]], [[LL_LPUART_ClearFlag_IDLE]], [[LL_LPUART_ClearFlag_NE]], [[LL_LPUART_ClearFlag_ORE]], [[LL_LPUART_ClearFlag_PE]], [[LL_LPUART_ClearFlag_TC]], [[LL_LPUART_ClearFlag_WKUP]], [[LL_LPUART_ClearFlag_nCTS]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
