---
tags: [reference, register, stm32l412, tim]
status: stub
gen: fe1e2303b8a9
---
# TIM2_CCMR2_Input

**capture/compare mode register 2 (input mode)**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x01C` |
| Address | TIM2: `0x4000001C` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:12] | [[TIM2_CCMR2_Input.IC4F|IC4F]] | read-write | Input capture 4 filter |
| [11:10] | [[TIM2_CCMR2_Input.IC4PSC|IC4PSC]] | read-write | Input capture 4 prescaler |
| [9:8] | [[TIM2_CCMR2_Input.CC4S|CC4S]] | read-write | Capture/Compare 4 selection |
| [7:4] | [[TIM2_CCMR2_Input.IC3F|IC3F]] | read-write | Input capture 3 filter |
| [3:2] | [[TIM2_CCMR2_Input.IC3PSC|IC3PSC]] | read-write | Input capture 3 prescaler |
| [1:0] | [[TIM2_CCMR2_Input.CC3S|CC3S]] | read-write | Capture/Compare 3 selection |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
