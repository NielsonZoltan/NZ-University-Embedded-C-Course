---
tags: [reference, register, stm32l412, tim]
status: stub
gen: af5a5cb5f6a1
---
# TIM1_CCR1

**capture/compare register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x034` |
| Address | TIM1: `0x40012C34` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CCR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_CCR1.CCR1|CCR1]] | read-write | Capture/Compare 1 value |

## Driver functions that use it
[[LL_TIM_IC_GetCaptureCH1]], [[LL_TIM_OC_GetCompareCH1]], [[LL_TIM_OC_SetCompareCH1]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
