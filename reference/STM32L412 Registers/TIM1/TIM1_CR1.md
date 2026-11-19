---
tags: [reference, register, stm32l412, tim]
status: stub
gen: b8d18b09ee0e
---
# TIM1_CR1

**control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x000` |
| Address | TIM1: `0x40012C00` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [9:8] | [[TIM1_CR1.CKD|CKD]] | read-write | Clock division |
| [7] | [[TIM1_CR1.ARPE|ARPE]] | read-write | Auto-reload preload enable |
| [6:5] | [[TIM1_CR1.CMS|CMS]] | read-write | Center-aligned mode selection |
| [4] | [[TIM1_CR1.DIR|DIR]] | read-write | Direction |
| [3] | [[TIM1_CR1.OPM|OPM]] | read-write | One-pulse mode |
| [2] | [[TIM1_CR1.URS|URS]] | read-write | Update request source |
| [1] | [[TIM1_CR1.UDIS|UDIS]] | read-write | Update disable |
| [0] | [[TIM1_CR1.CEN|CEN]] | read-write | Counter enable |

## Driver functions that use it
[[LL_TIM_DisableARRPreload]], [[LL_TIM_DisableCounter]], [[LL_TIM_DisableUIFRemap]], [[LL_TIM_DisableUpdateEvent]], [[LL_TIM_EnableARRPreload]], [[LL_TIM_EnableCounter]], [[LL_TIM_EnableUIFRemap]], [[LL_TIM_EnableUpdateEvent]], [[LL_TIM_GetClockDivision]], [[LL_TIM_GetCounterMode]], [[LL_TIM_GetDirection]], [[LL_TIM_GetOnePulseMode]], [[LL_TIM_GetUpdateSource]], [[LL_TIM_IsEnabledARRPreload]], [[LL_TIM_IsEnabledCounter]], [[LL_TIM_IsEnabledUpdateEvent]], [[LL_TIM_SetClockDivision]], [[LL_TIM_SetCounterMode]], [[LL_TIM_SetOnePulseMode]], [[LL_TIM_SetUpdateSource]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
