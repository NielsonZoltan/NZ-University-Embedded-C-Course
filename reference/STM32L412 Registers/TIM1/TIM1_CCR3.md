---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 626e170d6f5f
---
# TIM1_CCR3

**capture/compare register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x03C` |
| Address | TIM1: `0x40012C3C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CCR3` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_CCR3.CCR3|CCR3]] | read-write | Capture/Compare value |

## Driver functions that use it
[[LL_TIM_IC_GetCaptureCH3]], [[LL_TIM_OC_GetCompareCH3]], [[LL_TIM_OC_SetCompareCH3]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
