---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 401d63b678d9
---
# TIM1_BDTR

**break and dead-time register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x044` |
| Address | TIM1: `0x40012C44` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->BDTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [25] | [[TIM1_BDTR.BK2P|BK2P]] | read-write | Break 2 polarity |
| [24] | [[TIM1_BDTR.BK2E|BK2E]] | read-write | Break 2 enable |
| [23:20] | [[TIM1_BDTR.BK2F|BK2F]] | read-write | Break 2 filter |
| [19:16] | [[TIM1_BDTR.BKF|BKF]] | read-write | Break filter |
| [15] | [[TIM1_BDTR.MOE|MOE]] | read-write | Main output enable |
| [14] | [[TIM1_BDTR.AOE|AOE]] | read-write | Automatic output enable |
| [13] | [[TIM1_BDTR.BKP|BKP]] | read-write | Break polarity |
| [12] | [[TIM1_BDTR.BKE|BKE]] | read-write | Break enable |
| [11] | [[TIM1_BDTR.OSSR|OSSR]] | read-write | Off-state selection for Run mode |
| [10] | [[TIM1_BDTR.OSSI|OSSI]] | read-write | Off-state selection for Idle mode |
| [9:8] | [[TIM1_BDTR.LOCK|LOCK]] | read-write | Lock configuration |
| [7:0] | [[TIM1_BDTR.DTG|DTG]] | read-write | Dead-time generator setup |

## Driver functions that use it
[[LL_TIM_CC_SetLockLevel]], [[LL_TIM_ConfigBRK]], [[LL_TIM_ConfigBRK2]], [[LL_TIM_DisableAllOutputs]], [[LL_TIM_DisableAutomaticOutput]], [[LL_TIM_DisableBRK]], [[LL_TIM_DisableBRK2]], [[LL_TIM_EnableAllOutputs]], [[LL_TIM_EnableAutomaticOutput]], [[LL_TIM_EnableBRK]], [[LL_TIM_EnableBRK2]], [[LL_TIM_IsEnabledAllOutputs]], [[LL_TIM_IsEnabledAutomaticOutput]], [[LL_TIM_OC_SetDeadTime]], [[LL_TIM_SetOffStates]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
