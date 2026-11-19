---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 0cd99b5f5958
---
# TIM1_DIER.CC3IE

**Capture/Compare 3 interrupt enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC3IE`, `TIM_DIER_CC3IE_Msk`, `TIM_DIER_CC3IE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_CC3IE;    // set
TIM1->DIER &= ~TIM_DIER_CC3IE;   // clear
if (TIM1->DIER & TIM_DIER_CC3IE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableIT_CC3]], [[LL_TIM_EnableIT_CC3]], [[LL_TIM_IsEnabledIT_CC3]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
