---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 2032628cb99c
---
# TIM15_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x010` |
| Address | TIM15: `0x40014010` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[TIM15_SR.CC2OF|CC2OF]] | read-write | Capture/Compare 2 overcapture flag |
| [9] | [[TIM15_SR.CC1OF|CC1OF]] | read-write | Capture/Compare 1 overcapture flag |
| [7] | [[TIM15_SR.BIF|BIF]] | read-write | Break interrupt flag |
| [6] | [[TIM15_SR.TIF|TIF]] | read-write | Trigger interrupt flag |
| [5] | [[TIM15_SR.COMIF|COMIF]] | read-write | COM interrupt flag |
| [2] | [[TIM15_SR.CC2IF|CC2IF]] | read-write | Capture/Compare 2 interrupt flag |
| [1] | [[TIM15_SR.CC1IF|CC1IF]] | read-write | Capture/compare 1 interrupt flag |
| [0] | [[TIM15_SR.UIF|UIF]] | read-write | Update interrupt flag |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
