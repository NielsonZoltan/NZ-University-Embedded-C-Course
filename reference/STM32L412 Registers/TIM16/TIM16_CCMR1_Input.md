---
tags: [reference, register, stm32l412, tim]
status: stub
gen: bae43e151a52
---
# TIM16_CCMR1_Input

**capture/compare mode register 1 (input mode)**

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
| [7:4] | [[TIM16_CCMR1_Input.IC1F|IC1F]] | read-write | Input capture 1 filter |
| [3:2] | [[TIM16_CCMR1_Input.IC1PSC|IC1PSC]] | read-write | Input capture 1 prescaler |
| [1:0] | [[TIM16_CCMR1_Input.CC1S|CC1S]] | read-write | Capture/Compare 1 selection |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
