---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 7907516d90e3
---
# TIM1_CCR5

**capture/compare register 4**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x058` |
| Address | TIM1: `0x40012C58` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CCR5` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[TIM1_CCR5.GC5C3|GC5C3]] | read-write | Group Channel 5 and Channel 3 |
| [30] | [[TIM1_CCR5.GC5C2|GC5C2]] | read-write | Group Channel 5 and Channel 2 |
| [29] | [[TIM1_CCR5.GC5C1|GC5C1]] | read-write | Group Channel 5 and Channel 1 |
| [15:0] | [[TIM1_CCR5.CCR5|CCR5]] | read-write | Capture/Compare value |

## Driver functions that use it
[[LL_TIM_OC_GetCompareCH5]], [[LL_TIM_OC_SetCompareCH5]], [[LL_TIM_SetCH5CombinedChannels]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
