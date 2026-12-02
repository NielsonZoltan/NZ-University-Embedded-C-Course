---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: bc731da9bab3
---
# TIM1_CR1.CKD

**Clock division**

| | |
|---|---|
| Register | [[TIM1_CR1]] |
| Bits | `[9:8]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_CKD`, `TIM_CR1_CKD_Msk`, `TIM_CR1_CKD_Pos` |

## In C
```c
uint32_t v = (TIM1->CR1 & TIM_CR1_CKD_Msk) >> TIM_CR1_CKD_Pos;  // read
TIM1->CR1 = (TIM1->CR1 & ~TIM_CR1_CKD_Msk) | (new_value << TIM_CR1_CKD_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_GetClockDivision]], [[LL_TIM_SetClockDivision]]

## Related
- [[TIM1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
