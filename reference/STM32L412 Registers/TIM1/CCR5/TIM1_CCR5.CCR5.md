---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: a1e10cd21cfd
---
# TIM1_CCR5.CCR5

**Capture/Compare value**

| | |
|---|---|
| Register | [[TIM1_CCR5]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR5_CCR5`, `TIM_CCR5_CCR5_Msk`, `TIM_CCR5_CCR5_Pos` |

## In C
```c
uint32_t v = (TIM1->CCR5 & TIM_CCR5_CCR5_Msk) >> TIM_CCR5_CCR5_Pos;  // read
TIM1->CCR5 = (TIM1->CCR5 & ~TIM_CCR5_CCR5_Msk) | (new_value << TIM_CCR5_CCR5_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_OC_GetCompareCH5]], [[LL_TIM_OC_SetCompareCH5]]

## Related
- [[TIM1_CCR5]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
