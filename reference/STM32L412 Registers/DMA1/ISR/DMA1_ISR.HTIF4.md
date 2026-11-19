---
tags: [reference, bitfield, stm32l412, dma]
status: stub
gen: 091eca9a110a
---
# DMA1_ISR.HTIF4

**Channel x half transfer flag (x = 1 ..7)**

| | |
|---|---|
| Register | [[DMA1_ISR]] |
| Bits | `[14]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DMA_ISR_HTIF4`, `DMA_ISR_HTIF4_Msk`, `DMA_ISR_HTIF4_Pos` |

## In C
```c
DMA1->ISR |= DMA_ISR_HTIF4;    // set
DMA1->ISR &= ~DMA_ISR_HTIF4;   // clear
if (DMA1->ISR & DMA_ISR_HTIF4) { }  // test
```

## Driver functions that use it
[[LL_DMA_IsActiveFlag_HT4]]

## Related
- [[DMA1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
