---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: ff5a3ee0b135
---
# TIM1_DIER.UDE

**Update DMA request enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_UDE`, `TIM_DIER_UDE_Msk`, `TIM_DIER_UDE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_UDE;    // set
TIM1->DIER &= ~TIM_DIER_UDE;   // clear
if (TIM1->DIER & TIM_DIER_UDE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableDMAReq_UPDATE]], [[LL_TIM_EnableDMAReq_UPDATE]], [[LL_TIM_IsEnabledDMAReq_UPDATE]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
