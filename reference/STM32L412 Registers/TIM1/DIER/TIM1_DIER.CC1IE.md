---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3f71ce5e46ed
---
# TIM1_DIER.CC1IE

**Capture/Compare 1 interrupt enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC1IE`, `TIM_DIER_CC1IE_Msk`, `TIM_DIER_CC1IE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_CC1IE;    // set
TIM1->DIER &= ~TIM_DIER_CC1IE;   // clear
if (TIM1->DIER & TIM_DIER_CC1IE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableIT_CC1]], [[LL_TIM_EnableIT_CC1]], [[LL_TIM_IsEnabledIT_CC1]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
