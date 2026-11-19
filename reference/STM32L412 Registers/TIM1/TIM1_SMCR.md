---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 768d3f6ec13c
---
# TIM1_SMCR

**slave mode control register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x008` |
| Address | TIM1: `0x40012C08` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->SMCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[TIM1_SMCR.ETP|ETP]] | read-write | External trigger polarity |
| [14] | [[TIM1_SMCR.ECE|ECE]] | read-write | External clock enable |
| [13:12] | [[TIM1_SMCR.ETPS|ETPS]] | read-write | External trigger prescaler |
| [11:8] | [[TIM1_SMCR.ETF|ETF]] | read-write | External trigger filter |
| [7] | [[TIM1_SMCR.MSM|MSM]] | read-write | Master/Slave mode |
| [6:4] | [[TIM1_SMCR.TS|TS]] | read-write | Trigger selection |
| [3] | [[TIM1_SMCR.OCCS|OCCS]] | read-write | OCREF clear selection |
| [2:0] | [[TIM1_SMCR.SMS|SMS]] | read-write | Slave mode selection |

## Driver functions that use it
[[LL_TIM_ConfigETR]], [[LL_TIM_DisableExternalClock]], [[LL_TIM_DisableMasterSlaveMode]], [[LL_TIM_EnableExternalClock]], [[LL_TIM_EnableMasterSlaveMode]], [[LL_TIM_IsEnabledExternalClock]], [[LL_TIM_IsEnabledMasterSlaveMode]], [[LL_TIM_SetClockSource]], [[LL_TIM_SetEncoderMode]], [[LL_TIM_SetOCRefClearInputSource]], [[LL_TIM_SetSlaveMode]], [[LL_TIM_SetTriggerInput]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
