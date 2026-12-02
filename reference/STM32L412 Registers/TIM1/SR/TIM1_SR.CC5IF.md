---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 7e4e0cdba53f
---
# TIM1_SR.CC5IF

**Compare 5 interrupt flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_CC5IF`, `TIM_SR_CC5IF_Msk`, `TIM_SR_CC5IF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_CC5IF;    // set
TIM1->SR &= ~TIM_SR_CC5IF;   // clear
if (TIM1->SR & TIM_SR_CC5IF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_CC5]], [[LL_TIM_IsActiveFlag_CC5]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
