---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 6b633045e552
---
# TIM2_CR1

**control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x000` |
| Address | TIM2: `0x40000000` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [11] | [[TIM2_CR1.UIFREMAP|UIFREMAP]] | read-write | UIF status bit remapping |
| [9:8] | [[TIM2_CR1.CKD|CKD]] | read-write | Clock division |
| [7] | [[TIM2_CR1.ARPE|ARPE]] | read-write | Auto-reload preload enable |
| [6:5] | [[TIM2_CR1.CMS|CMS]] | read-write | Center-aligned mode selection |
| [4] | [[TIM2_CR1.DIR|DIR]] | read-write | Direction |
| [3] | [[TIM2_CR1.OPM|OPM]] | read-write | One-pulse mode |
| [2] | [[TIM2_CR1.URS|URS]] | read-write | Update request source |
| [1] | [[TIM2_CR1.UDIS|UDIS]] | read-write | Update disable |
| [0] | [[TIM2_CR1.CEN|CEN]] | read-write | Counter enable |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
