---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 2aadd5941c61
---
# TIM16_CR1

**control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x000` |
| Address | TIM16: `0x40014400` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM16->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [11] | [[TIM16_CR1.UIFREMAP|UIFREMAP]] | read-write | UIF status bit remapping |
| [9:8] | [[TIM16_CR1.CKD|CKD]] | read-write | Clock division |
| [7] | [[TIM16_CR1.ARPE|ARPE]] | read-write | Auto-reload preload enable |
| [3] | [[TIM16_CR1.OPM|OPM]] | read-write | One-pulse mode |
| [2] | [[TIM16_CR1.URS|URS]] | read-write | Update request source |
| [1] | [[TIM16_CR1.UDIS|UDIS]] | read-write | Update disable |
| [0] | [[TIM16_CR1.CEN|CEN]] | read-write | Counter enable |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
