---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 66d06fa56ec9
---
# TIM1_EGR

**event generation register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x014` |
| Address | TIM1: `0x40012C14` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `TIM1->EGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[TIM1_EGR.B2G|B2G]] | write-only | Break 2 generation |
| [7] | [[TIM1_EGR.BG|BG]] | write-only | Break generation |
| [6] | [[TIM1_EGR.TG|TG]] | write-only | Trigger generation |
| [5] | [[TIM1_EGR.COMG|COMG]] | write-only | Capture/Compare control update generation |
| [4] | [[TIM1_EGR.CC4G|CC4G]] | write-only | Capture/compare 4 generation |
| [3] | [[TIM1_EGR.CC3G|CC3G]] | write-only | Capture/compare 3 generation |
| [2] | [[TIM1_EGR.CC2G|CC2G]] | write-only | Capture/compare 2 generation |
| [1] | [[TIM1_EGR.CC1G|CC1G]] | write-only | Capture/compare 1 generation |
| [0] | [[TIM1_EGR.UG|UG]] | write-only | Update generation |

## Driver functions that use it
[[LL_TIM_GenerateEvent_BRK]], [[LL_TIM_GenerateEvent_BRK2]], [[LL_TIM_GenerateEvent_CC1]], [[LL_TIM_GenerateEvent_CC2]], [[LL_TIM_GenerateEvent_CC3]], [[LL_TIM_GenerateEvent_CC4]], [[LL_TIM_GenerateEvent_COM]], [[LL_TIM_GenerateEvent_TRIG]], [[LL_TIM_GenerateEvent_UPDATE]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
