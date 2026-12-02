---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 96417102b5e8
---
# TIM1_CR1.CMS

**Center-aligned mode selection**

| | |
|---|---|
| Register | [[TIM1_CR1]] |
| Bits | `[6:5]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_CMS`, `TIM_CR1_CMS_Msk`, `TIM_CR1_CMS_Pos` |

## In C
```c
uint32_t v = (TIM1->CR1 & TIM_CR1_CMS_Msk) >> TIM_CR1_CMS_Pos;  // read
TIM1->CR1 = (TIM1->CR1 & ~TIM_CR1_CMS_Msk) | (new_value << TIM_CR1_CMS_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_GetCounterMode]], [[LL_TIM_SetCounterMode]]

## Related
- [[TIM1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
