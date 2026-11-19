---
tags: [reference, register, stm32l412, tim]
status: stub
gen: dff97a57e01b
---
# TIM15_DIER

**DMA/Interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x00C` |
| Address | TIM15: `0x4001400C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->DIER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[TIM15_DIER.TDE|TDE]] | read-write | Trigger DMA request enable |
| [13] | [[TIM15_DIER.COMDE|COMDE]] | read-write | COM DMA request enable |
| [10] | [[TIM15_DIER.CC2DE|CC2DE]] | read-write | Capture/Compare 2 DMA request enable |
| [9] | [[TIM15_DIER.CC1DE|CC1DE]] | read-write | Capture/Compare 1 DMA request enable |
| [8] | [[TIM15_DIER.UDE|UDE]] | read-write | Update DMA request enable |
| [7] | [[TIM15_DIER.BIE|BIE]] | read-write | Break interrupt enable |
| [6] | [[TIM15_DIER.TIE|TIE]] | read-write | Trigger interrupt enable |
| [5] | [[TIM15_DIER.COMIE|COMIE]] | read-write | COM interrupt enable |
| [2] | [[TIM15_DIER.CC2IE|CC2IE]] | read-write | Capture/Compare 2 interrupt enable |
| [1] | [[TIM15_DIER.CC1IE|CC1IE]] | read-write | Capture/Compare 1 interrupt enable |
| [0] | [[TIM15_DIER.UIE|UIE]] | read-write | Update interrupt enable |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
