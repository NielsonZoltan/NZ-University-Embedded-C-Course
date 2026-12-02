---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 1dcd30026ab6
---
# TIM15_ARR

**auto-reload register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x02C` |
| Address | TIM15: `0x4001402C` |
| Reset value | `0x0000FFFF` |
| Access | read-write |
| In C (CMSIS) | `TIM15->ARR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM15_ARR.ARR|ARR]] | read-write | Auto-reload value |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
