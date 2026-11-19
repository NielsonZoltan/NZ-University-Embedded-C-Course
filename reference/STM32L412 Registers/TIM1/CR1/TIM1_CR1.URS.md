---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: b36aeb9ec1d0
---
# TIM1_CR1.URS

**Update request source**

| | |
|---|---|
| Register | [[TIM1_CR1]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_URS`, `TIM_CR1_URS_Msk`, `TIM_CR1_URS_Pos` |

## In C
```c
TIM1->CR1 |= TIM_CR1_URS;    // set
TIM1->CR1 &= ~TIM_CR1_URS;   // clear
if (TIM1->CR1 & TIM_CR1_URS) { }  // test
```

## Driver functions that use it
[[LL_TIM_GetUpdateSource]], [[LL_TIM_SetUpdateSource]]

## Related
- [[TIM1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
