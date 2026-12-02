---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 4360180fd2a2
---
# TIM1_CR2.TI1S

**TI1 selection**

| | |
|---|---|
| Register | [[TIM1_CR2]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_TI1S`, `TIM_CR2_TI1S_Msk`, `TIM_CR2_TI1S_Pos` |

## In C
```c
TIM1->CR2 |= TIM_CR2_TI1S;    // set
TIM1->CR2 &= ~TIM_CR2_TI1S;   // clear
if (TIM1->CR2 & TIM_CR2_TI1S) { }  // test
```

## Driver functions that use it
[[LL_TIM_IC_DisableXORCombination]], [[LL_TIM_IC_EnableXORCombination]], [[LL_TIM_IC_IsEnabledXORCombination]]

## Related
- [[TIM1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
