---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 8a049d0ef907
---
# TIM6_DIER

**DMA/Interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM6|TIM6]] |
| Offset | `0x00C` |
| Address | TIM6: `0x4000100C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM6->DIER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[TIM6_DIER.UDE|UDE]] | read-write | Update DMA request enable |
| [0] | [[TIM6_DIER.UIE|UIE]] | read-write | Update interrupt enable |

## Related
- [[STM32L412 TIM6]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
