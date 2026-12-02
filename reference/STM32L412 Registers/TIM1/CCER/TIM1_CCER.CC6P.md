---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d9cac26fe049
---
# TIM1_CCER.CC6P

**Capture/Compare 6 output polarity**

| | |
|---|---|
| Register | [[TIM1_CCER]] |
| Bits | `[21]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC6P`, `TIM_CCER_CC6P_Msk`, `TIM_CCER_CC6P_Pos` |

## In C
```c
TIM1->CCER |= TIM_CCER_CC6P;    // set
TIM1->CCER &= ~TIM_CCER_CC6P;   // clear
if (TIM1->CCER & TIM_CCER_CC6P) { }  // test
```

## Driver functions that use it
[[LL_TIM_OC_GetPolarity]], [[LL_TIM_OC_SetPolarity]]

## Related
- [[TIM1_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
