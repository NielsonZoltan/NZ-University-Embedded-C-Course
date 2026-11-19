---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: a76c0d33cb3e
---
# TIM1_CCR2.CCR2

**Capture/Compare 2 value**

| | |
|---|---|
| Register | [[TIM1_CCR2]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR2_CCR2`, `TIM_CCR2_CCR2_Msk`, `TIM_CCR2_CCR2_Pos` |

## In C
```c
uint32_t v = (TIM1->CCR2 & TIM_CCR2_CCR2_Msk) >> TIM_CCR2_CCR2_Pos;  // read
TIM1->CCR2 = (TIM1->CCR2 & ~TIM_CCR2_CCR2_Msk) | (new_value << TIM_CCR2_CCR2_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_IC_GetCaptureCH2]], [[LL_TIM_OC_GetCompareCH2]], [[LL_TIM_OC_SetCompareCH2]]

## Related
- [[TIM1_CCR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
