---
tags: [reference, register, stm32l412, tim]
status: stub
gen: fef5d4862eba
---
# TIM1_CNT

**counter**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x024` |
| Address | TIM1: `0x40012C24` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `TIM1->CNT` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[TIM1_CNT.UIFCPY|UIFCPY]] | read-only | UIF copy |
| [15:0] | [[TIM1_CNT.CNT|CNT]] | read-write | counter value |

## Driver functions that use it
[[LL_TIM_GetCounter]], [[LL_TIM_SetCounter]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
