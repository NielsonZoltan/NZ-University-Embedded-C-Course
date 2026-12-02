---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 36d516eaacc9
---
# TIM1_DIER.COMDE

**COM DMA request enable**

| | |
|---|---|
| Register | [[TIM1_DIER]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_COMDE`, `TIM_DIER_COMDE_Msk`, `TIM_DIER_COMDE_Pos` |

## In C
```c
TIM1->DIER |= TIM_DIER_COMDE;    // set
TIM1->DIER &= ~TIM_DIER_COMDE;   // clear
if (TIM1->DIER & TIM_DIER_COMDE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableDMAReq_COM]], [[LL_TIM_EnableDMAReq_COM]], [[LL_TIM_IsEnabledDMAReq_COM]]

## Related
- [[TIM1_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
