---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 678c0c3391f0
---
# TIM1_CCMR3_Output

**capture/compare mode register 2 (output mode)**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x054` |
| Address | TIM1: `0x40012C54` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [24] | [[TIM1_CCMR3_Output.OC6M_bit3|OC6M_bit3]] | read-write | Output Compare 6 mode bit 3 |
| [16] | [[TIM1_CCMR3_Output.OC5M_bit3|OC5M_bit3]] | read-write | Output Compare 5 mode bit 3 |
| [15] | [[TIM1_CCMR3_Output.OC6CE|OC6CE]] | read-write | Output compare 6 clear enable |
| [14:12] | [[TIM1_CCMR3_Output.OC6M|OC6M]] | read-write | Output compare 6 mode |
| [11] | [[TIM1_CCMR3_Output.OC6PE|OC6PE]] | read-write | Output compare 6 preload enable |
| [10] | [[TIM1_CCMR3_Output.OC6FE|OC6FE]] | read-write | Output compare 6 fast enable |
| [7] | [[TIM1_CCMR3_Output.OC5CE|OC5CE]] | read-write | Output compare 5 clear enable |
| [6:4] | [[TIM1_CCMR3_Output.OC5M|OC5M]] | read-write | Output compare 5 mode |
| [3] | [[TIM1_CCMR3_Output.OC5PE|OC5PE]] | read-write | Output compare 5 preload enable |
| [2] | [[TIM1_CCMR3_Output.OC5FE|OC5FE]] | read-write | Output compare 5 fast enable |

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
