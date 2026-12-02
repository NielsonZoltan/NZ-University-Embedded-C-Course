---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 38e46451b56b
---
# USART2_TDR

**Transmit data register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x028` |
| Address | USART2: `0x40004428`, USART3: `0x40004828` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART2->TDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8:0] | [[USART2_TDR.TDR|TDR]] | read-write | Transmit data value |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
