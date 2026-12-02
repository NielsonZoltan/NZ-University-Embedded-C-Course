---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 51742063f457
---
# TIM6_ARR

**auto-reload register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM6|TIM6]] |
| Offset | `0x02C` |
| Address | TIM6: `0x4000102C` |
| Reset value | `0x0000FFFF` |
| Access | read-write |
| In C (CMSIS) | `TIM6->ARR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM6_ARR.ARR|ARR]] | read-write | Low Auto-reload value |

## Related
- [[STM32L412 TIM6]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
