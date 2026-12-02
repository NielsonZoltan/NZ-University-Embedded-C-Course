---
tags: [reference, bitfield, stm32l412, dma]
status: stub
gen: 9bc6f0244ee5
---
# DMA1_ISR.GIF1

**Channel x global interrupt flag (x = 1 ..7)**

| | |
|---|---|
| Register | [[DMA1_ISR]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DMA_ISR_GIF1`, `DMA_ISR_GIF1_Msk`, `DMA_ISR_GIF1_Pos` |

## In C
```c
DMA1->ISR |= DMA_ISR_GIF1;    // set
DMA1->ISR &= ~DMA_ISR_GIF1;   // clear
if (DMA1->ISR & DMA_ISR_GIF1) { }  // test
```

## Driver functions that use it
[[LL_DMA_IsActiveFlag_GI1]]

## Related
- [[DMA1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
