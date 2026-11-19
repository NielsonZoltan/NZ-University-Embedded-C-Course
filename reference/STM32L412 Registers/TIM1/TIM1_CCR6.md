---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 872819d047f0
---
# TIM1_CCR6

**capture/compare register 4**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x05C` |
| Address | TIM1: `0x40012C5C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CCR6` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_CCR6.CCR6|CCR6]] | read-write | Capture/Compare value |

## Driver functions that use it
[[LL_TIM_OC_GetCompareCH6]], [[LL_TIM_OC_SetCompareCH6]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
