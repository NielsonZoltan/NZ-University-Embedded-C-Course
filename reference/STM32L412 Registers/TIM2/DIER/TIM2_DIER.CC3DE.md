---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: e6a7b56ce042
---
# TIM2_DIER.CC3DE

**Capture/Compare 3 DMA request enable**

| | |
|---|---|
| Register | [[TIM2_DIER]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC3DE`, `TIM_DIER_CC3DE_Msk`, `TIM_DIER_CC3DE_Pos` |

## In C
```c
TIM2->DIER |= TIM_DIER_CC3DE;    // set
TIM2->DIER &= ~TIM_DIER_CC3DE;   // clear
if (TIM2->DIER & TIM_DIER_CC3DE) { }  // test
```

## Related
- [[TIM2_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
