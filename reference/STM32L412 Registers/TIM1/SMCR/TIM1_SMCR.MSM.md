---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 804fb6ce2e74
---
# TIM1_SMCR.MSM

**Master/Slave mode**

| | |
|---|---|
| Register | [[TIM1_SMCR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_MSM`, `TIM_SMCR_MSM_Msk`, `TIM_SMCR_MSM_Pos` |

## In C
```c
TIM1->SMCR |= TIM_SMCR_MSM;    // set
TIM1->SMCR &= ~TIM_SMCR_MSM;   // clear
if (TIM1->SMCR & TIM_SMCR_MSM) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableMasterSlaveMode]], [[LL_TIM_EnableMasterSlaveMode]], [[LL_TIM_IsEnabledMasterSlaveMode]]

## Related
- [[TIM1_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
