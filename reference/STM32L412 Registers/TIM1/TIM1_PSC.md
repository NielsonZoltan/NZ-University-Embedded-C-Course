---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 0d5ea26ba31d
---
# TIM1_PSC

**prescaler**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x028` |
| Address | TIM1: `0x40012C28` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->PSC` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_PSC.PSC|PSC]] | read-write | Prescaler value |

## Driver functions that use it
[[LL_TIM_GetPrescaler]], [[LL_TIM_SetPrescaler]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
