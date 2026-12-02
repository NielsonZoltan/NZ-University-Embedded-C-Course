---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 0f3c849ae1e3
---
# TIM2_ARR

**auto-reload register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x02C` |
| Address | TIM2: `0x4000002C` |
| Reset value | `0xFFFFFFFF` |
| Access | read-write |
| In C (CMSIS) | `TIM2->ARR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[TIM2_ARR.ARR_H|ARR_H]] | read-write | High Auto-reload value (TIM2 only) |
| [15:0] | [[TIM2_ARR.ARR_L|ARR_L]] | read-write | Low Auto-reload value |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
