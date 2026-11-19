---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c2685f207025
---
# TIM1_BDTR.BK2F

**Break 2 filter**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[23:20]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_BK2F`, `TIM_BDTR_BK2F_Msk`, `TIM_BDTR_BK2F_Pos` |

## In C
```c
uint32_t v = (TIM1->BDTR & TIM_BDTR_BK2F_Msk) >> TIM_BDTR_BK2F_Pos;  // read
TIM1->BDTR = (TIM1->BDTR & ~TIM_BDTR_BK2F_Msk) | (new_value << TIM_BDTR_BK2F_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_ConfigBRK2]]

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
