---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: fc7d15312c71
---
# TIM2_DIER.CC2DE

**Capture/Compare 2 DMA request enable**

| | |
|---|---|
| Register | [[TIM2_DIER]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DIER_CC2DE`, `TIM_DIER_CC2DE_Msk`, `TIM_DIER_CC2DE_Pos` |

## In C
```c
TIM2->DIER |= TIM_DIER_CC2DE;    // set
TIM2->DIER &= ~TIM_DIER_CC2DE;   // clear
if (TIM2->DIER & TIM_DIER_CC2DE) { }  // test
```

## Related
- [[TIM2_DIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
