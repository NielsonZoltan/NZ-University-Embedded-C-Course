---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 7e380f3c7f16
---
# TIM16_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x010` |
| Address | TIM16: `0x40014410` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM16->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [9] | [[TIM16_SR.CC1OF|CC1OF]] | read-write | Capture/Compare 1 overcapture flag |
| [7] | [[TIM16_SR.BIF|BIF]] | read-write | Break interrupt flag |
| [5] | [[TIM16_SR.COMIF|COMIF]] | read-write | COM interrupt flag |
| [1] | [[TIM16_SR.CC1IF|CC1IF]] | read-write | Capture/compare 1 interrupt flag |
| [0] | [[TIM16_SR.UIF|UIF]] | read-write | Update interrupt flag |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
