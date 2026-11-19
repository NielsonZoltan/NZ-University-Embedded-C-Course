---
tags: [reference, register, stm32l412, tim]
status: stub
gen: ec613a8a01d0
---
# TIM16_CCER

**capture/compare enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x020` |
| Address | TIM16: `0x40014420` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM16->CCER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [3] | [[TIM16_CCER.CC1NP|CC1NP]] | read-write | Capture/Compare 1 output Polarity |
| [2] | [[TIM16_CCER.CC1NE|CC1NE]] | read-write | Capture/Compare 1 complementary output enable |
| [1] | [[TIM16_CCER.CC1P|CC1P]] | read-write | Capture/Compare 1 output Polarity |
| [0] | [[TIM16_CCER.CC1E|CC1E]] | read-write | Capture/Compare 1 output enable |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
