---
tags: [reference, register, stm32l412, tim]
status: stub
gen: dfc0df640de0
---
# TIM16_ARR

**auto-reload register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x02C` |
| Address | TIM16: `0x4001442C` |
| Reset value | `0x0000FFFF` |
| Access | read-write |
| In C (CMSIS) | `TIM16->ARR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM16_ARR.ARR|ARR]] | read-write | Auto-reload value |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
