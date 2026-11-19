---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: f82f022a1940
---
# TIM16_SR.CC1OF

**Capture/Compare 1 overcapture flag**

| | |
|---|---|
| Register | [[TIM16_SR]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC1OF`, `TIM_SR_CC1OF_Msk`, `TIM_SR_CC1OF_Pos` |

## In C
```c
TIM16->SR |= TIM_SR_CC1OF;    // set
TIM16->SR &= ~TIM_SR_CC1OF;   // clear
if (TIM16->SR & TIM_SR_CC1OF) { }  // test
```

## Related
- [[TIM16_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
