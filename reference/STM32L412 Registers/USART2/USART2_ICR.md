---
tags: [reference, register, stm32l412, usart]
status: stub
gen: ddc1aa8cc889
---
# USART2_ICR

**Interrupt flag clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x020` |
| Address | USART2: `0x40004420`, USART3: `0x40004820` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `USART2->ICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [20] | [[USART2_ICR.WUCF|WUCF]] | write-only | Wakeup from Stop mode clear flag |
| [17] | [[USART2_ICR.CMCF|CMCF]] | write-only | Character match clear flag |
| [12] | [[USART2_ICR.EOBCF|EOBCF]] | write-only | End of block clear flag |
| [11] | [[USART2_ICR.RTOCF|RTOCF]] | write-only | Receiver timeout clear flag |
| [9] | [[USART2_ICR.CTSCF|CTSCF]] | write-only | CTS clear flag |
| [8] | [[USART2_ICR.LBDCF|LBDCF]] | write-only | LIN break detection clear flag |
| [6] | [[USART2_ICR.TCCF|TCCF]] | write-only | Transmission complete clear flag |
| [4] | [[USART2_ICR.IDLECF|IDLECF]] | write-only | Idle line detected clear flag |
| [3] | [[USART2_ICR.ORECF|ORECF]] | write-only | Overrun error clear flag |
| [2] | [[USART2_ICR.NCF|NCF]] | write-only | Noise detected clear flag |
| [1] | [[USART2_ICR.FECF|FECF]] | write-only | Framing error clear flag |
| [0] | [[USART2_ICR.PECF|PECF]] | write-only | Parity error clear flag |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
