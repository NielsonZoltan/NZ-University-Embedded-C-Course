---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 21ed56d27aa1
---
# TIM1_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x010` |
| Address | TIM1: `0x40012C10` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [17] | [[TIM1_SR.CC6IF|CC6IF]] | read-write | Compare 6 interrupt flag |
| [16] | [[TIM1_SR.CC5IF|CC5IF]] | read-write | Compare 5 interrupt flag |
| [13] | [[TIM1_SR.SBIF|SBIF]] | read-write | System Break interrupt flag |
| [12] | [[TIM1_SR.CC4OF|CC4OF]] | read-write | Capture/Compare 4 overcapture flag |
| [11] | [[TIM1_SR.CC3OF|CC3OF]] | read-write | Capture/Compare 3 overcapture flag |
| [10] | [[TIM1_SR.CC2OF|CC2OF]] | read-write | Capture/compare 2 overcapture flag |
| [9] | [[TIM1_SR.CC1OF|CC1OF]] | read-write | Capture/Compare 1 overcapture flag |
| [7] | [[TIM1_SR.BIF|BIF]] | read-write | Break interrupt flag |
| [6] | [[TIM1_SR.TIF|TIF]] | read-write | Trigger interrupt flag |
| [5] | [[TIM1_SR.COMIF|COMIF]] | read-write | COM interrupt flag |
| [4] | [[TIM1_SR.CC4IF|CC4IF]] | read-write | Capture/Compare 4 interrupt flag |
| [3] | [[TIM1_SR.CC3IF|CC3IF]] | read-write | Capture/Compare 3 interrupt flag |
| [2] | [[TIM1_SR.CC2IF|CC2IF]] | read-write | Capture/Compare 2 interrupt flag |
| [1] | [[TIM1_SR.CC1IF|CC1IF]] | read-write | Capture/compare 1 interrupt flag |
| [0] | [[TIM1_SR.UIF|UIF]] | read-write | Update interrupt flag |

## Driver functions that use it
[[LL_TIM_ClearFlag_BRK]], [[LL_TIM_ClearFlag_BRK2]], [[LL_TIM_ClearFlag_CC1]], [[LL_TIM_ClearFlag_CC1OVR]], [[LL_TIM_ClearFlag_CC2]], [[LL_TIM_ClearFlag_CC2OVR]], [[LL_TIM_ClearFlag_CC3]], [[LL_TIM_ClearFlag_CC3OVR]], [[LL_TIM_ClearFlag_CC4]], [[LL_TIM_ClearFlag_CC4OVR]], [[LL_TIM_ClearFlag_CC5]], [[LL_TIM_ClearFlag_CC6]], [[LL_TIM_ClearFlag_COM]], [[LL_TIM_ClearFlag_SYSBRK]], [[LL_TIM_ClearFlag_TRIG]], [[LL_TIM_ClearFlag_UPDATE]], [[LL_TIM_IsActiveFlag_BRK]], [[LL_TIM_IsActiveFlag_BRK2]], [[LL_TIM_IsActiveFlag_CC1]], [[LL_TIM_IsActiveFlag_CC1OVR]], [[LL_TIM_IsActiveFlag_CC2]], [[LL_TIM_IsActiveFlag_CC2OVR]], [[LL_TIM_IsActiveFlag_CC3]], [[LL_TIM_IsActiveFlag_CC3OVR]], [[LL_TIM_IsActiveFlag_CC4]], [[LL_TIM_IsActiveFlag_CC4OVR]], [[LL_TIM_IsActiveFlag_CC5]], [[LL_TIM_IsActiveFlag_CC6]], [[LL_TIM_IsActiveFlag_COM]], [[LL_TIM_IsActiveFlag_SYSBRK]], [[LL_TIM_IsActiveFlag_TRIG]], [[LL_TIM_IsActiveFlag_UPDATE]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
