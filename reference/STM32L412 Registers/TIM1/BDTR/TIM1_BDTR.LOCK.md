---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 70b3d814ec08
---
# TIM1_BDTR.LOCK

**Lock configuration**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[9:8]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_LOCK`, `TIM_BDTR_LOCK_Msk`, `TIM_BDTR_LOCK_Pos` |

## In C
```c
uint32_t v = (TIM1->BDTR & TIM_BDTR_LOCK_Msk) >> TIM_BDTR_LOCK_Pos;  // read
TIM1->BDTR = (TIM1->BDTR & ~TIM_BDTR_LOCK_Msk) | (new_value << TIM_BDTR_LOCK_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_CC_SetLockLevel]]

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
