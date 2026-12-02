---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 0311d01333dc
---
# TIM1_CCR2

**capture/compare register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x038` |
| Address | TIM1: `0x40012C38` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CCR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_CCR2.CCR2|CCR2]] | read-write | Capture/Compare 2 value |

## Driver functions that use it
[[LL_TIM_IC_GetCaptureCH2]], [[LL_TIM_OC_GetCompareCH2]], [[LL_TIM_OC_SetCompareCH2]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
