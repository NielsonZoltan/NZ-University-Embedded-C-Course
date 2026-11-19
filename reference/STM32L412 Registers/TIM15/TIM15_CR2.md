---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 0ea822a02836
---
# TIM15_CR2

**control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x004` |
| Address | TIM15: `0x40014004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[TIM15_CR2.OIS2|OIS2]] | read-write | Output idle state 2 (OC2 output) |
| [9] | [[TIM15_CR2.OIS1N|OIS1N]] | read-write | Output Idle state 1 |
| [8] | [[TIM15_CR2.OIS1|OIS1]] | read-write | Output Idle state 1 |
| [7] | [[TIM15_CR2.TI1S|TI1S]] | read-write | TI1 selection |
| [6:4] | [[TIM15_CR2.MMS|MMS]] | read-write | Master mode selection |
| [3] | [[TIM15_CR2.CCDS|CCDS]] | read-write | Capture/compare DMA selection |
| [2] | [[TIM15_CR2.CCUS|CCUS]] | read-write | Capture/compare control update selection |
| [0] | [[TIM15_CR2.CCPC|CCPC]] | read-write | Capture/compare preloaded control |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
