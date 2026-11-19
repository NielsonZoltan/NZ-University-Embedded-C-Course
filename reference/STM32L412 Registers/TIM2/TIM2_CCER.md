---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 85a5ce593496
---
# TIM2_CCER

**capture/compare enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x020` |
| Address | TIM2: `0x40000020` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CCER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[TIM2_CCER.CC4NP|CC4NP]] | read-write | Capture/Compare 4 output Polarity |
| [13] | [[TIM2_CCER.CC4P|CC4P]] | read-write | Capture/Compare 3 output Polarity |
| [12] | [[TIM2_CCER.CC4E|CC4E]] | read-write | Capture/Compare 4 output enable |
| [11] | [[TIM2_CCER.CC3NP|CC3NP]] | read-write | Capture/Compare 3 output Polarity |
| [9] | [[TIM2_CCER.CC3P|CC3P]] | read-write | Capture/Compare 3 output Polarity |
| [8] | [[TIM2_CCER.CC3E|CC3E]] | read-write | Capture/Compare 3 output enable |
| [7] | [[TIM2_CCER.CC2NP|CC2NP]] | read-write | Capture/Compare 2 output Polarity |
| [5] | [[TIM2_CCER.CC2P|CC2P]] | read-write | Capture/Compare 2 output Polarity |
| [4] | [[TIM2_CCER.CC2E|CC2E]] | read-write | Capture/Compare 2 output enable |
| [3] | [[TIM2_CCER.CC1NP|CC1NP]] | read-write | Capture/Compare 1 output Polarity |
| [1] | [[TIM2_CCER.CC1P|CC1P]] | read-write | Capture/Compare 1 output Polarity |
| [0] | [[TIM2_CCER.CC1E|CC1E]] | read-write | Capture/Compare 1 output enable |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
