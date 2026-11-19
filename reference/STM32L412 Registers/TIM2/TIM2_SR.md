---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 8f6069009893
---
# TIM2_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x010` |
| Address | TIM2: `0x40000010` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12] | [[TIM2_SR.CC4OF|CC4OF]] | read-write | Capture/Compare 4 overcapture flag |
| [11] | [[TIM2_SR.CC3OF|CC3OF]] | read-write | Capture/Compare 3 overcapture flag |
| [10] | [[TIM2_SR.CC2OF|CC2OF]] | read-write | Capture/compare 2 overcapture flag |
| [9] | [[TIM2_SR.CC1OF|CC1OF]] | read-write | Capture/Compare 1 overcapture flag |
| [6] | [[TIM2_SR.TIF|TIF]] | read-write | Trigger interrupt flag |
| [4] | [[TIM2_SR.CC4IF|CC4IF]] | read-write | Capture/Compare 4 interrupt flag |
| [3] | [[TIM2_SR.CC3IF|CC3IF]] | read-write | Capture/Compare 3 interrupt flag |
| [2] | [[TIM2_SR.CC2IF|CC2IF]] | read-write | Capture/Compare 2 interrupt flag |
| [1] | [[TIM2_SR.CC1IF|CC1IF]] | read-write | Capture/compare 1 interrupt flag |
| [0] | [[TIM2_SR.UIF|UIF]] | read-write | Update interrupt flag |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
