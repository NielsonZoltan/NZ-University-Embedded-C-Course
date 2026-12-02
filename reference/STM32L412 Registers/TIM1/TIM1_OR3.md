---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 393db958f5e2
---
# TIM1_OR3

**DMA address for full transfer**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x064` |
| Address | TIM1: `0x40012C64` |
| Reset value | `0x00000001` |
| Access | read-write |
| In C (CMSIS) | `TIM1->OR3` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [11] | [[TIM1_OR3.BK2CMP2P|BK2CMP2P]] | read-write | BRK2 COMP2 input polarity |
| [10] | [[TIM1_OR3.BK2CMP1P|BK2CMP1P]] | read-write | BRK2 COMP1 input polarity |
| [9] | [[TIM1_OR3.BK2INP|BK2INP]] | read-write | BRK2 BKIN input polarity |
| [2] | [[TIM1_OR3.BK2CMP2E|BK2CMP2E]] | read-write | BRK2 COMP2 enable |
| [1] | [[TIM1_OR3.BK2CMP1E|BK2CMP1E]] | read-write | BRK2 COMP1 enable |
| [0] | [[TIM1_OR3.BK2INE|BK2INE]] | read-write | BRK2 BKIN input enable |

## Driver functions that use it
[[LL_TIM_DisableBreakInputSource]], [[LL_TIM_EnableBreakInputSource]], [[LL_TIM_SetBreakInputSourcePolarity]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
