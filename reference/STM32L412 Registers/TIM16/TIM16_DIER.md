---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 07744f13bd02
---
# TIM16_DIER

**DMA/Interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x00C` |
| Address | TIM16: `0x4001440C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM16->DIER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [13] | [[TIM16_DIER.COMDE|COMDE]] | read-write | COM DMA request enable |
| [9] | [[TIM16_DIER.CC1DE|CC1DE]] | read-write | Capture/Compare 1 DMA request enable |
| [8] | [[TIM16_DIER.UDE|UDE]] | read-write | Update DMA request enable |
| [7] | [[TIM16_DIER.BIE|BIE]] | read-write | Break interrupt enable |
| [5] | [[TIM16_DIER.COMIE|COMIE]] | read-write | COM interrupt enable |
| [1] | [[TIM16_DIER.CC1IE|CC1IE]] | read-write | Capture/Compare 1 interrupt enable |
| [0] | [[TIM16_DIER.UIE|UIE]] | read-write | Update interrupt enable |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
