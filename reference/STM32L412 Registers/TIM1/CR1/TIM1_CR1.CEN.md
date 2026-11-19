---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: e2bf3f428294
---
# TIM1_CR1.CEN

**Counter enable**

| | |
|---|---|
| Register | [[TIM1_CR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_CEN`, `TIM_CR1_CEN_Msk`, `TIM_CR1_CEN_Pos` |

## In C
```c
TIM1->CR1 |= TIM_CR1_CEN;    // set
TIM1->CR1 &= ~TIM_CR1_CEN;   // clear
if (TIM1->CR1 & TIM_CR1_CEN) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableCounter]], [[LL_TIM_EnableCounter]], [[LL_TIM_IsEnabledCounter]]

## Related
- [[TIM1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
