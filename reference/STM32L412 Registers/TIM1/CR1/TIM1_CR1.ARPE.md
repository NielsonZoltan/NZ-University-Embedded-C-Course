---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 93a4e3c29747
---
# TIM1_CR1.ARPE

**Auto-reload preload enable**

| | |
|---|---|
| Register | [[TIM1_CR1]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_ARPE`, `TIM_CR1_ARPE_Msk`, `TIM_CR1_ARPE_Pos` |

## In C
```c
TIM1->CR1 |= TIM_CR1_ARPE;    // set
TIM1->CR1 &= ~TIM_CR1_ARPE;   // clear
if (TIM1->CR1 & TIM_CR1_ARPE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableARRPreload]], [[LL_TIM_EnableARRPreload]], [[LL_TIM_IsEnabledARRPreload]]

## Related
- [[TIM1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
