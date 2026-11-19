---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 96b7d5b7362e
---
# TIM1_ARR

**auto-reload register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x02C` |
| Address | TIM1: `0x40012C2C` |
| Reset value | `0x0000FFFF` |
| Access | read-write |
| In C (CMSIS) | `TIM1->ARR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_ARR.ARR|ARR]] | read-write | Auto-reload value |

## Driver functions that use it
[[LL_TIM_GetAutoReload]], [[LL_TIM_SetAutoReload]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
