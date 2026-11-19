---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: cc40694ea81d
---
# TIM1_CCR3.CCR3

**Capture/Compare value**

| | |
|---|---|
| Register | [[TIM1_CCR3]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR3_CCR3`, `TIM_CCR3_CCR3_Msk`, `TIM_CCR3_CCR3_Pos` |

## In C
```c
uint32_t v = (TIM1->CCR3 & TIM_CCR3_CCR3_Msk) >> TIM_CCR3_CCR3_Pos;  // read
TIM1->CCR3 = (TIM1->CCR3 & ~TIM_CCR3_CCR3_Msk) | (new_value << TIM_CCR3_CCR3_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_IC_GetCaptureCH3]], [[LL_TIM_OC_GetCompareCH3]], [[LL_TIM_OC_SetCompareCH3]]

## Related
- [[TIM1_CCR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
