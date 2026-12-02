---
tags: [reference, register, stm32l412, tim]
status: stub
gen: cd2a3249510f
---
# TIM1_OR2

**DMA address for full transfer**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x060` |
| Address | TIM1: `0x40012C60` |
| Reset value | `0x00000001` |
| Access | read-write |
| In C (CMSIS) | `TIM1->OR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16:14] | [[TIM1_OR2.ETRSEL|ETRSEL]] | read-write | ETR source selection |
| [11] | [[TIM1_OR2.BKCMP2P|BKCMP2P]] | read-write | BRK COMP2 input polarity |
| [10] | [[TIM1_OR2.BKCMP1P|BKCMP1P]] | read-write | BRK COMP1 input polarity |
| [9] | [[TIM1_OR2.BKINP|BKINP]] | read-write | BRK BKIN input polarity |
| [8] | [[TIM1_OR2.BKDFBK0E|BKDFBK0E]] | read-write | BRK DFSDM_BREAK0 enable |
| [2] | [[TIM1_OR2.BKCMP2E|BKCMP2E]] | read-write | BRK COMP2 enable |
| [1] | [[TIM1_OR2.BKCMP1E|BKCMP1E]] | read-write | BRK COMP1 enable |
| [0] | [[TIM1_OR2.BKINE|BKINE]] | read-write | BRK BKIN input enable |

## Driver functions that use it
[[LL_TIM_SetETRSource]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
