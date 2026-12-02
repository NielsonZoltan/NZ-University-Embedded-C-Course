---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 02ba9bfc06e8
---
# TIM2_DMAR

**DMA address for full transfer**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x04C` |
| Address | TIM2: `0x4000004C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->DMAR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM2_DMAR.DMAB|DMAB]] | read-write | DMA register for burst accesses |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
