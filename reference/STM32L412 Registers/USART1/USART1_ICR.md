---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 57f600aa4d25
---
# USART1_ICR

**Interrupt flag clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x020` |
| Address | USART1: `0x40013820` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `USART1->ICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [20] | [[USART1_ICR.WUCF|WUCF]] | write-only | Wakeup from Stop mode clear flag |
| [17] | [[USART1_ICR.CMCF|CMCF]] | write-only | Character match clear flag |
| [12] | [[USART1_ICR.EOBCF|EOBCF]] | write-only | End of block clear flag |
| [11] | [[USART1_ICR.RTOCF|RTOCF]] | write-only | Receiver timeout clear flag |
| [9] | [[USART1_ICR.CTSCF|CTSCF]] | write-only | CTS clear flag |
| [8] | [[USART1_ICR.LBDCF|LBDCF]] | write-only | LIN break detection clear flag |
| [6] | [[USART1_ICR.TCCF|TCCF]] | write-only | Transmission complete clear flag |
| [4] | [[USART1_ICR.IDLECF|IDLECF]] | write-only | Idle line detected clear flag |
| [3] | [[USART1_ICR.ORECF|ORECF]] | write-only | Overrun error clear flag |
| [2] | [[USART1_ICR.NCF|NCF]] | write-only | Noise detected clear flag |
| [1] | [[USART1_ICR.FECF|FECF]] | write-only | Framing error clear flag |
| [0] | [[USART1_ICR.PECF|PECF]] | write-only | Parity error clear flag |

## Driver functions that use it
[[LL_USART_ClearFlag_CM]], [[LL_USART_ClearFlag_EOB]], [[LL_USART_ClearFlag_FE]], [[LL_USART_ClearFlag_IDLE]], [[LL_USART_ClearFlag_LBD]], [[LL_USART_ClearFlag_NE]], [[LL_USART_ClearFlag_ORE]], [[LL_USART_ClearFlag_PE]], [[LL_USART_ClearFlag_RTO]], [[LL_USART_ClearFlag_TC]], [[LL_USART_ClearFlag_TCBGT]], [[LL_USART_ClearFlag_TXFE]], [[LL_USART_ClearFlag_UDR]], [[LL_USART_ClearFlag_WKUP]], [[LL_USART_ClearFlag_nCTS]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
