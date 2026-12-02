---
tags: [reference, register, stm32l412, tim]
status: stub
gen: e77789cf828e
---
# TIM15_DMAR

**DMA address for full transfer**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x04C` |
| Address | TIM15: `0x4001404C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->DMAR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[TIM15_DMAR.DMAB|DMAB]] | read-write | DMA register for burst accesses |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
