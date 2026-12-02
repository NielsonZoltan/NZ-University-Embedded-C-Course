---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 439db46f4277
---
# TIM1_CR1.DIR

**Direction**

| | |
|---|---|
| Register | [[TIM1_CR1]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_DIR`, `TIM_CR1_DIR_Msk`, `TIM_CR1_DIR_Pos` |

## In C
```c
TIM1->CR1 |= TIM_CR1_DIR;    // set
TIM1->CR1 &= ~TIM_CR1_DIR;   // clear
if (TIM1->CR1 & TIM_CR1_DIR) { }  // test
```

## Driver functions that use it
[[LL_TIM_GetDirection]]

## Related
- [[TIM1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
