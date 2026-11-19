---
tags: [reference, register, stm32l412, usart]
status: stub
gen: b3a536f9a434
---
# USART2_BRR

**Baud rate register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x00C` |
| Address | USART2: `0x4000440C`, USART3: `0x4000480C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART2->BRR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:4] | [[USART2_BRR.DIV_Mantissa|DIV_Mantissa]] | read-write | DIV_Mantissa |
| [3:0] | [[USART2_BRR.DIV_Fraction|DIV_Fraction]] | read-write | DIV_Fraction |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
