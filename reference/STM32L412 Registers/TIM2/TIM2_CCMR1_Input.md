---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 213a551c792f
---
# TIM2_CCMR1_Input

**capture/compare mode register 1 (input mode)**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x018` |
| Address | TIM2: `0x40000018` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:12] | [[TIM2_CCMR1_Input.IC2F|IC2F]] | read-write | Input capture 2 filter |
| [11:10] | [[TIM2_CCMR1_Input.IC2PSC|IC2PSC]] | read-write | Input capture 2 prescaler |
| [9:8] | [[TIM2_CCMR1_Input.CC2S|CC2S]] | read-write | Capture/compare 2 selection |
| [7:4] | [[TIM2_CCMR1_Input.IC1F|IC1F]] | read-write | Input capture 1 filter |
| [3:2] | [[TIM2_CCMR1_Input.IC1PSC|IC1PSC]] | read-write | Input capture 1 prescaler |
| [1:0] | [[TIM2_CCMR1_Input.CC1S|CC1S]] | read-write | Capture/Compare 1 selection |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
