---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3f2b38332713
---
# TIM1_DIER.CC2IE

**Capture/Compare 2 interrupt enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC2IE`, `TIM_DIER_CC2IE_Msk`, `TIM_DIER_CC2IE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_CC2IE;    // set
TIM1->DIER &= ~TIM_DIER_CC2IE;   // clear
if (TIM1->DIER & TIM_DIER_CC2IE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableIT_CC2]], [[LL_TIM_EnableIT_CC2]], [[LL_TIM_IsEnabledIT_CC2]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
