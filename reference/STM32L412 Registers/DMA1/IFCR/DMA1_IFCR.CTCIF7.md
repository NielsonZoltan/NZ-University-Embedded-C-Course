---
tags: [reference, bitfield, stm32l412, dma]
status: stub
gen: a0ef077275b9
---
# DMA1_IFCR.CTCIF7

**Channel x transfer complete clear (x = 1 ..7)**

| | |
|---|---|
| Register | [[DMA1_IFCR]] |
| Bits | `[25]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DMA_IFCR_CTCIF7`, `DMA_IFCR_CTCIF7_Msk`, `DMA_IFCR_CTCIF7_Pos` |

## In C
```c
DMA1->IFCR |= DMA_IFCR_CTCIF7;    // set
DMA1->IFCR &= ~DMA_IFCR_CTCIF7;   // clear
if (DMA1->IFCR & DMA_IFCR_CTCIF7) { }  // test
```

## Driver functions that use it
[[LL_DMA_ClearFlag_TC7]]

## Related
- [[DMA1_IFCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
