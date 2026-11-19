---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 85e9f2ab44ac
---
# TIM1_BDTR.BK2E

**Break 2 enable**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_BK2E`, `TIM_BDTR_BK2E_Msk`, `TIM_BDTR_BK2E_Pos` |

## In C
```c
TIM1->BDTR |= TIM_BDTR_BK2E;    // set
TIM1->BDTR &= ~TIM_BDTR_BK2E;   // clear
if (TIM1->BDTR & TIM_BDTR_BK2E) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableBRK2]], [[LL_TIM_EnableBRK2]]

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
