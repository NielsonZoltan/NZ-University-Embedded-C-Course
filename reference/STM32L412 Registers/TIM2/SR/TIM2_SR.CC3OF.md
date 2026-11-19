---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: bd01ea2dac67
---
# TIM2_SR.CC3OF

**Capture/Compare 3 overcapture flag**

| | |
|---|---|
| Register | [[TIM2_SR]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC3OF`, `TIM_SR_CC3OF_Msk`, `TIM_SR_CC3OF_Pos` |

## In C
```c
TIM2->SR |= TIM_SR_CC3OF;    // set
TIM2->SR &= ~TIM_SR_CC3OF;   // clear
if (TIM2->SR & TIM_SR_CC3OF) { }  // test
```

## Related
- [[TIM2_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
