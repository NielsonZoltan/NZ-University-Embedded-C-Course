---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 91a2feb55fa1
---
# TIM16_RCR

**repetition counter register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x030` |
| Address | TIM16: `0x40014430` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM16->RCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[TIM16_RCR.REP|REP]] | read-write | Repetition counter value |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
