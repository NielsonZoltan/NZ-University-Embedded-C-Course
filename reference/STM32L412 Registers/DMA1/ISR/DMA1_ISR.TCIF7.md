---
tags: [reference, bitfield, stm32l412, dma]
status: stub
gen: 6237a912125c
---
# DMA1_ISR.TCIF7

**Channel x transfer complete flag (x = 1 ..7)**

| | |
|---|---|
| Register | [[DMA1_ISR]] |
| Bits | `[25]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DMA_ISR_TCIF7`, `DMA_ISR_TCIF7_Msk`, `DMA_ISR_TCIF7_Pos` |

## In C
```c
DMA1->ISR |= DMA_ISR_TCIF7;    // set
DMA1->ISR &= ~DMA_ISR_TCIF7;   // clear
if (DMA1->ISR & DMA_ISR_TCIF7) { }  // test
```

## Driver functions that use it
[[LL_DMA_IsActiveFlag_TC7]]

## Related
- [[DMA1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
