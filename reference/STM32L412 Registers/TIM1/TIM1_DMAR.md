---
tags: [reference, register, stm32l412, tim]
status: stub
gen: fd51a155f89b
---
# TIM1_DMAR

**DMA address for full transfer**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x04C` |
| Address | TIM1: `0x40012C4C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->DMAR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM1_DMAR.DMAB|DMAB]] | read-write | DMA register for burst accesses |

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
