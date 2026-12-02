---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: b09eac10270e
---
# TIM1_CNT.CNT

**counter value**

| | |
|---|---|
| Register | [[TIM1_CNT]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CNT_CNT`, `TIM_CNT_CNT_Msk`, `TIM_CNT_CNT_Pos` |

## In C
```c
uint32_t v = (TIM1->CNT & TIM_CNT_CNT_Msk) >> TIM_CNT_CNT_Pos;  // read
TIM1->CNT = (TIM1->CNT & ~TIM_CNT_CNT_Msk) | (new_value << TIM_CNT_CNT_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_GetCounter]], [[LL_TIM_SetCounter]]

## Related
- [[TIM1_CNT]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
