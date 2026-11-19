---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3d85c92702ab
---
# TIM1_DIER.CC3DE

**Capture/Compare 3 DMA request enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC3DE`, `TIM_DIER_CC3DE_Msk`, `TIM_DIER_CC3DE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_CC3DE;    // set
TIM1->DIER &= ~TIM_DIER_CC3DE;   // clear
if (TIM1->DIER & TIM_DIER_CC3DE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableDMAReq_CC3]], [[LL_TIM_EnableDMAReq_CC3]], [[LL_TIM_IsEnabledDMAReq_CC3]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
