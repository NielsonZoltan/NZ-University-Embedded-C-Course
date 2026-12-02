---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 26ab3ce09c25
---
# TIM16_CCMR1_Output

**capture/compare mode register (output mode)**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x018` |
| Address | TIM16: `0x40014418` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[TIM16_CCMR1_Output.OC1M_3|OC1M_3]] | read-write | Output Compare 1 mode |
| [6:4] | [[TIM16_CCMR1_Output.OC1M|OC1M]] | read-write | Output Compare 1 mode |
| [3] | [[TIM16_CCMR1_Output.OC1PE|OC1PE]] | read-write | Output Compare 1 preload enable |
| [2] | [[TIM16_CCMR1_Output.OC1FE|OC1FE]] | read-write | Output Compare 1 fast enable |
| [1:0] | [[TIM16_CCMR1_Output.CC1S|CC1S]] | read-write | Capture/Compare 1 selection |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
