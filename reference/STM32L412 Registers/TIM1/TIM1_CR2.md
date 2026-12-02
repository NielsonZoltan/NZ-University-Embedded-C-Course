---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 6187aa3232a0
---
# TIM1_CR2

**control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x004` |
| Address | TIM1: `0x40012C04` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[TIM1_CR2.OIS4|OIS4]] | read-write | Output Idle state 4 |
| [13] | [[TIM1_CR2.OIS3N|OIS3N]] | read-write | Output Idle state 3 |
| [12] | [[TIM1_CR2.OIS3|OIS3]] | read-write | Output Idle state 3 |
| [11] | [[TIM1_CR2.OIS2N|OIS2N]] | read-write | Output Idle state 2 |
| [10] | [[TIM1_CR2.OIS2|OIS2]] | read-write | Output Idle state 2 |
| [9] | [[TIM1_CR2.OIS1N|OIS1N]] | read-write | Output Idle state 1 |
| [8] | [[TIM1_CR2.OIS1|OIS1]] | read-write | Output Idle state 1 |
| [7] | [[TIM1_CR2.TI1S|TI1S]] | read-write | TI1 selection |
| [6:4] | [[TIM1_CR2.MMS|MMS]] | read-write | Master mode selection |
| [3] | [[TIM1_CR2.CCDS|CCDS]] | read-write | Capture/compare DMA selection |
| [2] | [[TIM1_CR2.CCUS|CCUS]] | read-write | Capture/compare control update selection |
| [0] | [[TIM1_CR2.CCPC|CCPC]] | read-write | Capture/compare preloaded control |

## Driver functions that use it
[[LL_TIM_CC_DisablePreload]], [[LL_TIM_CC_EnablePreload]], [[LL_TIM_CC_GetDMAReqTrigger]], [[LL_TIM_CC_IsEnabledPreload]], [[LL_TIM_CC_SetDMAReqTrigger]], [[LL_TIM_CC_SetUpdate]], [[LL_TIM_IC_DisableXORCombination]], [[LL_TIM_IC_EnableXORCombination]], [[LL_TIM_IC_IsEnabledXORCombination]], [[LL_TIM_OC_ConfigOutput]], [[LL_TIM_OC_GetIdleState]], [[LL_TIM_OC_SetIdleState]], [[LL_TIM_SetTriggerOutput]], [[LL_TIM_SetTriggerOutput2]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
