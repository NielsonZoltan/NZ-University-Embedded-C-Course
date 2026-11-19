---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: ce8b5d90d986
---
# TIM1_SR.CC6IF

**Compare 6 interrupt flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC6IF`, `TIM_SR_CC6IF_Msk`, `TIM_SR_CC6IF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_CC6IF;    // set
TIM1->SR &= ~TIM_SR_CC6IF;   // clear
if (TIM1->SR & TIM_SR_CC6IF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_CC6]], [[LL_TIM_IsActiveFlag_CC6]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
