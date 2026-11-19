---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3aadfd6876e3
---
# TIM1_CR1.OPM

**One-pulse mode**

| | |
|---|---|
| Register | [[TIM1_CR1]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_OPM`, `TIM_CR1_OPM_Msk`, `TIM_CR1_OPM_Pos` |

## In C
```c
TIM1->CR1 |= TIM_CR1_OPM;    // set
TIM1->CR1 &= ~TIM_CR1_OPM;   // clear
if (TIM1->CR1 & TIM_CR1_OPM) { }  // test
```

## Driver functions that use it
[[LL_TIM_GetOnePulseMode]], [[LL_TIM_SetOnePulseMode]]

## Related
- [[TIM1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
