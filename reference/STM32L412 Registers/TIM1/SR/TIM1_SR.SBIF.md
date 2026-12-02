---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 43319aed82ed
---
# TIM1_SR.SBIF

**System Break interrupt flag**

| | |
|---|---|
| Register | [[TIM1_SR]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SR_SBIF`, `TIM_SR_SBIF_Msk`, `TIM_SR_SBIF_Pos` |

## In C
```c
TIM1->SR |= TIM_SR_SBIF;    // set
TIM1->SR &= ~TIM_SR_SBIF;   // clear
if (TIM1->SR & TIM_SR_SBIF) { }  // test
```

## Driver functions that use it
[[LL_TIM_ClearFlag_SYSBRK]], [[LL_TIM_IsActiveFlag_SYSBRK]]

## Related
- [[TIM1_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
