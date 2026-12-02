---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 68820fe17ccc
---
# TIM15_OR2

**TIM15 option register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x060` |
| Address | TIM15: `0x40014060` |
| Reset value | `0x00000001` |
| Access | read-write |
| In C (CMSIS) | `TIM15->OR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [11] | [[TIM15_OR2.BKCMP2P|BKCMP2P]] | read-write | BRK COMP2 input polarity |
| [10] | [[TIM15_OR2.BKCMP1P|BKCMP1P]] | read-write | BRK COMP1 input polarity |
| [9] | [[TIM15_OR2.BKINP|BKINP]] | read-write | BRK BKIN input polarity |
| [2] | [[TIM15_OR2.BKCMP2E|BKCMP2E]] | read-write | BRK COMP2 enable |
| [1] | [[TIM15_OR2.BKCMP1E|BKCMP1E]] | read-write | BRK COMP1 enable |
| [0] | [[TIM15_OR2.BKINE|BKINE]] | read-write | BRK BKIN input enable |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
