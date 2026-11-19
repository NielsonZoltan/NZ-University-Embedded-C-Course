---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 6c33b43a6e4c
---
# TIM15_CCER

**capture/compare enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x020` |
| Address | TIM15: `0x40014020` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->CCER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[TIM15_CCER.CC2NP|CC2NP]] | read-write | Capture/Compare 2 complementary output polarity |
| [5] | [[TIM15_CCER.CC2P|CC2P]] | read-write | Capture/Compare 2 output polarity |
| [4] | [[TIM15_CCER.CC2E|CC2E]] | read-write | Capture/Compare 2 output enable |
| [3] | [[TIM15_CCER.CC1NP|CC1NP]] | read-write | Capture/Compare 1 output Polarity |
| [2] | [[TIM15_CCER.CC1NE|CC1NE]] | read-write | Capture/Compare 1 complementary output enable |
| [1] | [[TIM15_CCER.CC1P|CC1P]] | read-write | Capture/Compare 1 output Polarity |
| [0] | [[TIM15_CCER.CC1E|CC1E]] | read-write | Capture/Compare 1 output enable |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
