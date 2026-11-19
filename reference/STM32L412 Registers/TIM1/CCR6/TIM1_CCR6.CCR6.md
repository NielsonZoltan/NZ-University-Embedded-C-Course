---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d5dea615aeed
---
# TIM1_CCR6.CCR6

**Capture/Compare value**

| | |
|---|---|
| Register | [[TIM1_CCR6]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR6_CCR6`, `TIM_CCR6_CCR6_Msk`, `TIM_CCR6_CCR6_Pos` |

## In C
```c
uint32_t v = (TIM1->CCR6 & TIM_CCR6_CCR6_Msk) >> TIM_CCR6_CCR6_Pos;  // read
TIM1->CCR6 = (TIM1->CCR6 & ~TIM_CCR6_CCR6_Msk) | (new_value << TIM_CCR6_CCR6_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_OC_GetCompareCH6]], [[LL_TIM_OC_SetCompareCH6]]

## Related
- [[TIM1_CCR6]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
