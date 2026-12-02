---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 0cc6db4eeb77
---
# TIM1_CCMR1_Input

**capture/compare mode register 1 (input mode)**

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
| [15:12] | [[TIM1_CCMR1_Input.IC2F|IC2F]] | read-write | Input capture 2 filter |
| [11:10] | [[TIM1_CCMR1_Input.IC2PSC|IC2PSC]] | read-write | Input capture 2 prescaler |
| [9:8] | [[TIM1_CCMR1_Input.CC2S|CC2S]] | read-write | Capture/Compare 2 selection |
| [7:4] | [[TIM1_CCMR1_Input.IC1F|IC1F]] | read-write | Input capture 1 filter |
| [3:2] | [[TIM1_CCMR1_Input.IC1PSC|IC1PSC]] | read-write | Input capture 1 prescaler |
| [1:0] | [[TIM1_CCMR1_Input.CC1S|CC1S]] | read-write | Capture/Compare 1 selection |

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
