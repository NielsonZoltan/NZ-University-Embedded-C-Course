---
tags: [reference, register, stm32l412, tim]
status: stub
gen: a7eb1e1aa2a4
---
# TIM1_CCER

**capture/compare enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x020` |
| Address | TIM1: `0x40012C20` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CCER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [21] | [[TIM1_CCER.CC6P|CC6P]] | read-write | Capture/Compare 6 output polarity |
| [20] | [[TIM1_CCER.CC6E|CC6E]] | read-write | Capture/Compare 6 output enable |
| [17] | [[TIM1_CCER.CC5P|CC5P]] | read-write | Capture/Compare 5 output polarity |
| [16] | [[TIM1_CCER.CC5E|CC5E]] | read-write | Capture/Compare 5 output enable |
| [15] | [[TIM1_CCER.CC4NP|CC4NP]] | read-write | Capture/Compare 4 complementary output polarity |
| [13] | [[TIM1_CCER.CC4P|CC4P]] | read-write | Capture/Compare 3 output Polarity |
| [12] | [[TIM1_CCER.CC4E|CC4E]] | read-write | Capture/Compare 4 output enable |
| [11] | [[TIM1_CCER.CC3NP|CC3NP]] | read-write | Capture/Compare 3 output Polarity |
| [10] | [[TIM1_CCER.CC3NE|CC3NE]] | read-write | Capture/Compare 3 complementary output enable |
| [9] | [[TIM1_CCER.CC3P|CC3P]] | read-write | Capture/Compare 3 output Polarity |
| [8] | [[TIM1_CCER.CC3E|CC3E]] | read-write | Capture/Compare 3 output enable |
| [7] | [[TIM1_CCER.CC2NP|CC2NP]] | read-write | Capture/Compare 2 output Polarity |
| [6] | [[TIM1_CCER.CC2NE|CC2NE]] | read-write | Capture/Compare 2 complementary output enable |
| [5] | [[TIM1_CCER.CC2P|CC2P]] | read-write | Capture/Compare 2 output Polarity |
| [4] | [[TIM1_CCER.CC2E|CC2E]] | read-write | Capture/Compare 2 output enable |
| [3] | [[TIM1_CCER.CC1NP|CC1NP]] | read-write | Capture/Compare 1 output Polarity |
| [2] | [[TIM1_CCER.CC1NE|CC1NE]] | read-write | Capture/Compare 1 complementary output enable |
| [1] | [[TIM1_CCER.CC1P|CC1P]] | read-write | Capture/Compare 1 output Polarity |
| [0] | [[TIM1_CCER.CC1E|CC1E]] | read-write | Capture/Compare 1 output enable |

## Driver functions that use it
[[LL_TIM_CC_DisableChannel]], [[LL_TIM_CC_EnableChannel]], [[LL_TIM_CC_IsEnabledChannel]], [[LL_TIM_IC_Config]], [[LL_TIM_IC_GetPolarity]], [[LL_TIM_IC_SetPolarity]], [[LL_TIM_OC_GetPolarity]], [[LL_TIM_OC_SetPolarity]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
