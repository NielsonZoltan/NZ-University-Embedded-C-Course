---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 9d4e51e5172f
---
# TIM1_CCMR1_Output

**capture/compare mode register 1 (output mode)**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x018` |
| Address | TIM1: `0x40012C18` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [24] | [[TIM1_CCMR1_Output.OC2M_3|OC2M_3]] | read-write | Output Compare 2 mode - bit 3 |
| [16] | [[TIM1_CCMR1_Output.OC1M_3|OC1M_3]] | read-write | Output Compare 1 mode - bit 3 |
| [15] | [[TIM1_CCMR1_Output.OC2CE|OC2CE]] | read-write | Output Compare 2 clear enable |
| [14:12] | [[TIM1_CCMR1_Output.OC2M|OC2M]] | read-write | Output Compare 2 mode |
| [11] | [[TIM1_CCMR1_Output.OC2PE|OC2PE]] | read-write | Output Compare 2 preload enable |
| [10] | [[TIM1_CCMR1_Output.OC2FE|OC2FE]] | read-write | Output Compare 2 fast enable |
| [9:8] | [[TIM1_CCMR1_Output.CC2S|CC2S]] | read-write | Capture/Compare 2 selection |
| [7] | [[TIM1_CCMR1_Output.OC1CE|OC1CE]] | read-write | Output Compare 1 clear enable |
| [6:4] | [[TIM1_CCMR1_Output.OC1M|OC1M]] | read-write | Output Compare 1 mode |
| [3] | [[TIM1_CCMR1_Output.OC1PE|OC1PE]] | read-write | Output Compare 1 preload enable |
| [2] | [[TIM1_CCMR1_Output.OC1FE|OC1FE]] | read-write | Output Compare 1 fast enable |
| [1:0] | [[TIM1_CCMR1_Output.CC1S|CC1S]] | read-write | Capture/Compare 1 selection |

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
