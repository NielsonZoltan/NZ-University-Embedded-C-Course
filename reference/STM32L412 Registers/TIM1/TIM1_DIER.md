---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 6cce2764a2e2
---
# TIM1_DIER

**DMA/Interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x00C` |
| Address | TIM1: `0x40012C0C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->DIER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[TIM1_DIER.TDE|TDE]] | read-write | Trigger DMA request enable |
| [13] | [[TIM1_DIER.COMDE|COMDE]] | read-write | COM DMA request enable |
| [12] | [[TIM1_DIER.CC4DE|CC4DE]] | read-write | Capture/Compare 4 DMA request enable |
| [11] | [[TIM1_DIER.CC3DE|CC3DE]] | read-write | Capture/Compare 3 DMA request enable |
| [10] | [[TIM1_DIER.CC2DE|CC2DE]] | read-write | Capture/Compare 2 DMA request enable |
| [9] | [[TIM1_DIER.CC1DE|CC1DE]] | read-write | Capture/Compare 1 DMA request enable |
| [8] | [[TIM1_DIER.UDE|UDE]] | read-write | Update DMA request enable |
| [7] | [[TIM1_DIER.BIE|BIE]] | read-write | Break interrupt enable |
| [6] | [[TIM1_DIER.TIE|TIE]] | read-write | Trigger interrupt enable |
| [5] | [[TIM1_DIER.COMIE|COMIE]] | read-write | COM interrupt enable |
| [4] | [[TIM1_DIER.CC4IE|CC4IE]] | read-write | Capture/Compare 4 interrupt enable |
| [3] | [[TIM1_DIER.CC3IE|CC3IE]] | read-write | Capture/Compare 3 interrupt enable |
| [2] | [[TIM1_DIER.CC2IE|CC2IE]] | read-write | Capture/Compare 2 interrupt enable |
| [1] | [[TIM1_DIER.CC1IE|CC1IE]] | read-write | Capture/Compare 1 interrupt enable |
| [0] | [[TIM1_DIER.UIE|UIE]] | read-write | Update interrupt enable |

## Driver functions that use it
[[LL_TIM_DisableDMAReq_CC1]], [[LL_TIM_DisableDMAReq_CC2]], [[LL_TIM_DisableDMAReq_CC3]], [[LL_TIM_DisableDMAReq_CC4]], [[LL_TIM_DisableDMAReq_COM]], [[LL_TIM_DisableDMAReq_TRIG]], [[LL_TIM_DisableDMAReq_UPDATE]], [[LL_TIM_DisableIT_BRK]], [[LL_TIM_DisableIT_CC1]], [[LL_TIM_DisableIT_CC2]], [[LL_TIM_DisableIT_CC3]], [[LL_TIM_DisableIT_CC4]], [[LL_TIM_DisableIT_COM]], [[LL_TIM_DisableIT_TRIG]], [[LL_TIM_DisableIT_UPDATE]], [[LL_TIM_EnableDMAReq_CC1]], [[LL_TIM_EnableDMAReq_CC2]], [[LL_TIM_EnableDMAReq_CC3]], [[LL_TIM_EnableDMAReq_CC4]], [[LL_TIM_EnableDMAReq_COM]], [[LL_TIM_EnableDMAReq_TRIG]], [[LL_TIM_EnableDMAReq_UPDATE]], [[LL_TIM_EnableIT_BRK]], [[LL_TIM_EnableIT_CC1]], [[LL_TIM_EnableIT_CC2]], [[LL_TIM_EnableIT_CC3]], [[LL_TIM_EnableIT_CC4]], [[LL_TIM_EnableIT_COM]], [[LL_TIM_EnableIT_TRIG]], [[LL_TIM_EnableIT_UPDATE]], [[LL_TIM_IsEnabledDMAReq_CC1]], [[LL_TIM_IsEnabledDMAReq_CC2]], [[LL_TIM_IsEnabledDMAReq_CC3]], [[LL_TIM_IsEnabledDMAReq_CC4]], [[LL_TIM_IsEnabledDMAReq_COM]], [[LL_TIM_IsEnabledDMAReq_TRIG]], [[LL_TIM_IsEnabledDMAReq_UPDATE]], [[LL_TIM_IsEnabledIT_BRK]], [[LL_TIM_IsEnabledIT_CC1]], [[LL_TIM_IsEnabledIT_CC2]], [[LL_TIM_IsEnabledIT_CC3]], [[LL_TIM_IsEnabledIT_CC4]], [[LL_TIM_IsEnabledIT_COM]], [[LL_TIM_IsEnabledIT_TRIG]], [[LL_TIM_IsEnabledIT_UPDATE]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
