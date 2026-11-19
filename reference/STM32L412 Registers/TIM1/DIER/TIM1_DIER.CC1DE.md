---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 375974103082
---
# TIM1_DIER.CC1DE

**Capture/Compare 1 DMA request enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC1DE`, `TIM_DIER_CC1DE_Msk`, `TIM_DIER_CC1DE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_CC1DE;    // set
TIM1->DIER &= ~TIM_DIER_CC1DE;   // clear
if (TIM1->DIER & TIM_DIER_CC1DE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableDMAReq_CC1]], [[LL_TIM_EnableDMAReq_CC1]], [[LL_TIM_IsEnabledDMAReq_CC1]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
