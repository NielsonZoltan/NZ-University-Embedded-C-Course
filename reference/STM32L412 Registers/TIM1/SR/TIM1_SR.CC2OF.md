---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 9146e68d1381
---
# TIM1_SR.CC2OF

**Capture/compare 2 overcapture flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC2OF`, `TIM_SR_CC2OF_Msk`, `TIM_SR_CC2OF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_CC2OF;    // set
TIM1->SR &= ~TIM_SR_CC2OF;   // clear
if (TIM1->SR & TIM_SR_CC2OF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_CC2OVR]], [[LL_TIM_IsActiveFlag_CC2OVR]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
