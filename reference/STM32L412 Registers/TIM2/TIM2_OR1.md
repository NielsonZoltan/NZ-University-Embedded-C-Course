---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 9a1bc79ece92
---
# TIM2_OR1

**TIM2 option register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x050` |
| Address | TIM2: `0x40000050` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->OR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [3:2] | [[TIM2_OR1.TI4_RMP|TI4_RMP]] | read-write | Input Capture 4 remap |
| [1] | [[TIM2_OR1.ETR1_RMP|ETR1_RMP]] | read-write | External trigger remap |
| [0] | [[TIM2_OR1.ITR1_RMP|ITR1_RMP]] | read-write | Internal trigger 1 remap |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
