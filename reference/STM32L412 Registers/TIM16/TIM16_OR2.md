---
tags: [reference, register, stm32l412, tim]
status: stub
gen: c1f7970d60ce
---
# TIM16_OR2

**TIM17 option register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x060` |
| Address | TIM16: `0x40014460` |
| Reset value | `0x00000001` |
| Access | read-write |
| In C (CMSIS) | `TIM16->OR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [11] | [[TIM16_OR2.BKCMP2P|BKCMP2P]] | read-write | BRK COMP2 input polarit |
| [10] | [[TIM16_OR2.BKCMP1P|BKCMP1P]] | read-write | BRK COMP1 input polarity |
| [9] | [[TIM16_OR2.BKINP|BKINP]] | read-write | BRK BKIN input polarity |
| [8] | [[TIM16_OR2.BKDFBK1E|BKDFBK1E]] | read-write | BRK DFSDM_BREAK1 enable |
| [2] | [[TIM16_OR2.BKCMP2E|BKCMP2E]] | read-write | BRK COMP2 enable |
| [1] | [[TIM16_OR2.BKCMP1E|BKCMP1E]] | read-write | BRK COMP1 enable |
| [0] | [[TIM16_OR2.BKINE|BKINE]] | read-write | BRK BKIN input enable |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
