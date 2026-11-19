---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 58bc8e7f397f
---
# TIM1_DIER.UIE

**Update interrupt enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_UIE`, `TIM_DIER_UIE_Msk`, `TIM_DIER_UIE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_UIE;    // set
TIM1->DIER &= ~TIM_DIER_UIE;   // clear
if (TIM1->DIER & TIM_DIER_UIE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableIT_UPDATE]], [[LL_TIM_EnableIT_UPDATE]], [[LL_TIM_IsEnabledIT_UPDATE]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
