---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 9aa3c3fe3ace
---
# USART2_RTOR

**Receiver timeout register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x014` |
| Address | USART2: `0x40004414`, USART3: `0x40004814` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART2->RTOR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:24] | [[USART2_RTOR.BLEN|BLEN]] | read-write | Block Length |
| [23:0] | [[USART2_RTOR.RTO|RTO]] | read-write | Receiver timeout value |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
