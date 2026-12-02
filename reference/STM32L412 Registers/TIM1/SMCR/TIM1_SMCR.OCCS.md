---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: ac25ba646f77
---
# TIM1_SMCR.OCCS

**OCREF clear selection**

| | |
|---|---|
| Register | [[TIM1_SMCR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_OCCS`, `TIM_SMCR_OCCS_Msk`, `TIM_SMCR_OCCS_Pos` |

## In C
```c
TIM1->SMCR |= TIM_SMCR_OCCS;    // set
TIM1->SMCR &= ~TIM_SMCR_OCCS;   // clear
if (TIM1->SMCR & TIM_SMCR_OCCS) { }  // test
```

## Driver functions that use it
[[LL_TIM_SetOCRefClearInputSource]]

## Related
- [[TIM1_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
