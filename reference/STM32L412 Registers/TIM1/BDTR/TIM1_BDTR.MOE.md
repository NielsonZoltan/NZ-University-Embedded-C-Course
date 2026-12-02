---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 05d21e02908a
---
# TIM1_BDTR.MOE

**Main output enable**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_MOE`, `TIM_BDTR_MOE_Msk`, `TIM_BDTR_MOE_Pos` |

## In C
```c
TIM1->BDTR |= TIM_BDTR_MOE;    // set
TIM1->BDTR &= ~TIM_BDTR_MOE;   // clear
if (TIM1->BDTR & TIM_BDTR_MOE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableAllOutputs]], [[LL_TIM_EnableAllOutputs]], [[LL_TIM_IsEnabledAllOutputs]]

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
