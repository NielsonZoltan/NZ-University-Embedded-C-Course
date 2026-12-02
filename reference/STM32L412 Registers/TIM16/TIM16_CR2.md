---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 9957c6a04056
---
# TIM16_CR2

**control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x004` |
| Address | TIM16: `0x40014404` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM16->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [9] | [[TIM16_CR2.OIS1N|OIS1N]] | read-write | Output Idle state 1 |
| [8] | [[TIM16_CR2.OIS1|OIS1]] | read-write | Output Idle state 1 |
| [3] | [[TIM16_CR2.CCDS|CCDS]] | read-write | Capture/compare DMA selection |
| [2] | [[TIM16_CR2.CCUS|CCUS]] | read-write | Capture/compare control update selection |
| [0] | [[TIM16_CR2.CCPC|CCPC]] | read-write | Capture/compare preloaded control |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
