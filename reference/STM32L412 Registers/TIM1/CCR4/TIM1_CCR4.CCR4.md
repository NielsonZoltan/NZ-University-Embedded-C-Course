---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: ec9ab8824e75
---
# TIM1_CCR4.CCR4

**Capture/Compare value**

| | |
|---|---|
| Register | [[TIM1_CCR4]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR4_CCR4`, `TIM_CCR4_CCR4_Msk`, `TIM_CCR4_CCR4_Pos` |

## In C
```c
uint32_t v = (TIM1->CCR4 & TIM_CCR4_CCR4_Msk) >> TIM_CCR4_CCR4_Pos;  // read
TIM1->CCR4 = (TIM1->CCR4 & ~TIM_CCR4_CCR4_Msk) | (new_value << TIM_CCR4_CCR4_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_IC_GetCaptureCH4]], [[LL_TIM_OC_GetCompareCH4]], [[LL_TIM_OC_SetCompareCH4]]

## Related
- [[TIM1_CCR4]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
