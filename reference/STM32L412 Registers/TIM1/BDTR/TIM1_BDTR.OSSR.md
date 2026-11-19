---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: eb53865e4dee
---
# TIM1_BDTR.OSSR

**Off-state selection for Run mode**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_OSSR`, `TIM_BDTR_OSSR_Msk`, `TIM_BDTR_OSSR_Pos` |

## In C
```c
TIM1->BDTR |= TIM_BDTR_OSSR;    // set
TIM1->BDTR &= ~TIM_BDTR_OSSR;   // clear
if (TIM1->BDTR & TIM_BDTR_OSSR) { }  // test
```

## Driver functions that use it
[[LL_TIM_SetOffStates]]

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
