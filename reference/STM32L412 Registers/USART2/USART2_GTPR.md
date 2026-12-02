---
tags: [reference, register, stm32l412, usart]
status: stub
gen: fe44fdf2b85a
---
# USART2_GTPR

**Guard time and prescaler register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART2|USART2]] |
| Offset | `0x010` |
| Address | USART2: `0x40004410`, USART3: `0x40004810` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART2->GTPR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:8] | [[USART2_GTPR.GT|GT]] | read-write | Guard time value |
| [7:0] | [[USART2_GTPR.PSC|PSC]] | read-write | Prescaler value |

## Related
- [[STM32L412 USART2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
