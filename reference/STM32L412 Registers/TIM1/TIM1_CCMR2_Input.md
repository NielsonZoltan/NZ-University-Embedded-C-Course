---
tags: [reference, register, stm32l412, tim]
status: stub
gen: c51236c06a61
---
# TIM1_CCMR2_Input

**capture/compare mode register 2 (input mode)**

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
| [15:12] | [[TIM1_CCMR2_Input.IC4F|IC4F]] | read-write | Input capture 4 filter |
| [11:10] | [[TIM1_CCMR2_Input.IC4PSC|IC4PSC]] | read-write | Input capture 4 prescaler |
| [9:8] | [[TIM1_CCMR2_Input.CC4S|CC4S]] | read-write | Capture/Compare 4 selection |
| [7:4] | [[TIM1_CCMR2_Input.IC3F|IC3F]] | read-write | Input capture 3 filter |
| [3:2] | [[TIM1_CCMR2_Input.IC3PSC|IC3PSC]] | read-write | Input capture 3 prescaler |
| [1:0] | [[TIM1_CCMR2_Input.CC3S|CC3S]] | read-write | Capture/compare 3 selection |

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
