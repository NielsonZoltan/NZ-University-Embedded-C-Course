---
tags: [reference, register, stm32l412, tim]
status: stub
gen: e7a6fda21be0
---
# TIM2_CR2

**control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x004` |
| Address | TIM2: `0x40000004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[TIM2_CR2.TI1S|TI1S]] | read-write | TI1 selection |
| [6:4] | [[TIM2_CR2.MMS|MMS]] | read-write | Master mode selection |
| [3] | [[TIM2_CR2.CCDS|CCDS]] | read-write | Capture/compare DMA selection |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
