---
tags: [reference, register, stm32l412, tim]
status: stub
gen: efb00e32a71d
---
# TIM1_RCR

**repetition counter register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x030` |
| Address | TIM1: `0x40012C30` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->RCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[TIM1_RCR.REP|REP]] | read-write | Repetition counter value |

## Driver functions that use it
[[LL_TIM_GetRepetitionCounter]], [[LL_TIM_SetRepetitionCounter]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
