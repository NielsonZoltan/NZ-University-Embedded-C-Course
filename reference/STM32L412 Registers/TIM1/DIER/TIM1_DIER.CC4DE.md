---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 2591cff0c561
---
# TIM1_DIER.CC4DE

**Capture/Compare 4 DMA request enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC4DE`, `TIM_DIER_CC4DE_Msk`, `TIM_DIER_CC4DE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_CC4DE;    // set
TIM1->DIER &= ~TIM_DIER_CC4DE;   // clear
if (TIM1->DIER & TIM_DIER_CC4DE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableDMAReq_CC4]], [[LL_TIM_EnableDMAReq_CC4]], [[LL_TIM_IsEnabledDMAReq_CC4]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
