---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 2024dc27ab99
---
# TIM1_CCER.CC4NP

**Capture/Compare 4 complementary output polarity**

| | |
|---|---|
| Register | [[TIM1_CCER]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC4NP`, `TIM_CCER_CC4NP_Msk`, `TIM_CCER_CC4NP_Pos` |

## In C
```c
TIM1->CCER |= TIM_CCER_CC4NP;    // set
TIM1->CCER &= ~TIM_CCER_CC4NP;   // clear
if (TIM1->CCER & TIM_CCER_CC4NP) { }  // test
```

## Driver functions that use it
[[LL_TIM_IC_Config]], [[LL_TIM_IC_GetPolarity]], [[LL_TIM_IC_SetPolarity]]

## Related
- [[TIM1_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
