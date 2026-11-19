---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 0bd80581f8cb
---
# TIM1_SR.CC4OF

**Capture/Compare 4 overcapture flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC4OF`, `TIM_SR_CC4OF_Msk`, `TIM_SR_CC4OF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_CC4OF;    // set
TIM1->SR &= ~TIM_SR_CC4OF;   // clear
if (TIM1->SR & TIM_SR_CC4OF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_CC4OVR]], [[LL_TIM_IsActiveFlag_CC4OVR]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
