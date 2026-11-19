---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 645834dbc4ad
---
# TIM1_CCMR2_Output

**capture/compare mode register 2 (output mode)**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x01C` |
| Address | TIM1: `0x40012C1C` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [24] | [[TIM1_CCMR2_Output.OC4M_3|OC4M_3]] | read-write | Output Compare 4 mode - bit 3 |
| [16] | [[TIM1_CCMR2_Output.OC3M_3|OC3M_3]] | read-write | Output Compare 3 mode - bit 3 |
| [15] | [[TIM1_CCMR2_Output.OC4CE|OC4CE]] | read-write | Output compare 4 clear enable |
| [14:12] | [[TIM1_CCMR2_Output.OC4M|OC4M]] | read-write | Output compare 4 mode |
| [11] | [[TIM1_CCMR2_Output.OC4PE|OC4PE]] | read-write | Output compare 4 preload enable |
| [10] | [[TIM1_CCMR2_Output.OC4FE|OC4FE]] | read-write | Output compare 4 fast enable |
| [9:8] | [[TIM1_CCMR2_Output.CC4S|CC4S]] | read-write | Capture/Compare 4 selection |
| [7] | [[TIM1_CCMR2_Output.OC3CE|OC3CE]] | read-write | Output compare 3 clear enable |
| [6:4] | [[TIM1_CCMR2_Output.OC3M|OC3M]] | read-write | Output compare 3 mode |
| [3] | [[TIM1_CCMR2_Output.OC3PE|OC3PE]] | read-write | Output compare 3 preload enable |
| [2] | [[TIM1_CCMR2_Output.OC3FE|OC3FE]] | read-write | Output compare 3 fast enable |
| [1:0] | [[TIM1_CCMR2_Output.CC3S|CC3S]] | read-write | Capture/Compare 3 selection |

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
