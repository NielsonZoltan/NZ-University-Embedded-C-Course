---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 12c74e90c1b5
---
# TIM1_SMCR.ECE

**External clock enable**

| | |
|---|---|
| Register | [[TIM1_SMCR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_ECE`, `TIM_SMCR_ECE_Msk`, `TIM_SMCR_ECE_Pos` |

## In C
```c
TIM1->SMCR |= TIM_SMCR_ECE;    // set
TIM1->SMCR &= ~TIM_SMCR_ECE;   // clear
if (TIM1->SMCR & TIM_SMCR_ECE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableExternalClock]], [[LL_TIM_EnableExternalClock]], [[LL_TIM_IsEnabledExternalClock]], [[LL_TIM_SetClockSource]]

## Related
- [[TIM1_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
