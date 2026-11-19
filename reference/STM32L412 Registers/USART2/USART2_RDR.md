---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 880209763db0
---
# USART2_RDR

**Receive data register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x024` |
| Address | USART2: `0x40004424`, USART3: `0x40004824` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `USART2->RDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8:0] | [[USART2_RDR.RDR|RDR]] | read-only | Receive data value |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
