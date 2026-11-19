---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 77ea8c63634d
---
# TIM1_BDTR.BKE

**Break enable**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_BKE`, `TIM_BDTR_BKE_Msk`, `TIM_BDTR_BKE_Pos` |

## In C
```c
TIM1->BDTR |= TIM_BDTR_BKE;    // set
TIM1->BDTR &= ~TIM_BDTR_BKE;   // clear
if (TIM1->BDTR & TIM_BDTR_BKE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableBRK]], [[LL_TIM_EnableBRK]]

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
