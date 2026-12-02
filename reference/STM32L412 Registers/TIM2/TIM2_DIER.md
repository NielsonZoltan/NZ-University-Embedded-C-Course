---
tags: [reference, register, stm32l412, tim]
status: stub
gen: a7a9df41194f
---
# TIM2_DIER

**DMA/Interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x00C` |
| Address | TIM2: `0x4000000C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->DIER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[TIM2_DIER.TDE|TDE]] | read-write | Trigger DMA request enable |
| [12] | [[TIM2_DIER.CC4DE|CC4DE]] | read-write | Capture/Compare 4 DMA request enable |
| [11] | [[TIM2_DIER.CC3DE|CC3DE]] | read-write | Capture/Compare 3 DMA request enable |
| [10] | [[TIM2_DIER.CC2DE|CC2DE]] | read-write | Capture/Compare 2 DMA request enable |
| [9] | [[TIM2_DIER.CC1DE|CC1DE]] | read-write | Capture/Compare 1 DMA request enable |
| [8] | [[TIM2_DIER.UDE|UDE]] | read-write | Update DMA request enable |
| [6] | [[TIM2_DIER.TIE|TIE]] | read-write | Trigger interrupt enable |
| [4] | [[TIM2_DIER.CC4IE|CC4IE]] | read-write | Capture/Compare 4 interrupt enable |
| [3] | [[TIM2_DIER.CC3IE|CC3IE]] | read-write | Capture/Compare 3 interrupt enable |
| [2] | [[TIM2_DIER.CC2IE|CC2IE]] | read-write | Capture/Compare 2 interrupt enable |
| [1] | [[TIM2_DIER.CC1IE|CC1IE]] | read-write | Capture/Compare 1 interrupt enable |
| [0] | [[TIM2_DIER.UIE|UIE]] | read-write | Update interrupt enable |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
