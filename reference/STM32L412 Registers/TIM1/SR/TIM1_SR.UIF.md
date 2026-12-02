---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 249d434bef9c
---
# TIM1_SR.UIF

**Update interrupt flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_UIF`, `TIM_SR_UIF_Msk`, `TIM_SR_UIF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_UIF;    // set
TIM1->SR &= ~TIM_SR_UIF;   // clear
if (TIM1->SR & TIM_SR_UIF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_UPDATE]], [[LL_TIM_IsActiveFlag_UPDATE]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
