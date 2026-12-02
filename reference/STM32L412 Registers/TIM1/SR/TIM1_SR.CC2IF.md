---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 75c174f594fc
---
# TIM1_SR.CC2IF

**Capture/Compare 2 interrupt flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC2IF`, `TIM_SR_CC2IF_Msk`, `TIM_SR_CC2IF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_CC2IF;    // set
TIM1->SR &= ~TIM_SR_CC2IF;   // clear
if (TIM1->SR & TIM_SR_CC2IF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_CC2]], [[LL_TIM_IsActiveFlag_CC2]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
