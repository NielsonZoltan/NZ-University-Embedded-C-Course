---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 67e758cf5cf3
---
# TIM1_CCR4

**capture/compare register 4**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x040` |
| Address | TIM1: `0x40012C40` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CCR4` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_CCR4.CCR4|CCR4]] | read-write | Capture/Compare value |

## Driver functions that use it
[[LL_TIM_IC_GetCaptureCH4]], [[LL_TIM_OC_GetCompareCH4]], [[LL_TIM_OC_SetCompareCH4]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
