---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3f3336a6160f
---
# TIM1_SR.COMIF

**COM interrupt flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_COMIF`, `TIM_SR_COMIF_Msk`, `TIM_SR_COMIF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_COMIF;    // set
TIM1->SR &= ~TIM_SR_COMIF;   // clear
if (TIM1->SR & TIM_SR_COMIF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_COM]], [[LL_TIM_IsActiveFlag_COM]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
