---
tags: [reference, register, stm32l412, dma]
status: stub
gen: 7faeea447804
---
# DMA1_ISR

**interrupt status register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x000` |
| Address | DMA1: `0x40020000`, DMA2: `0x40020400` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `DMA1->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [27] | [[DMA1_ISR.TEIF7|TEIF7]] | read-only | Channel x transfer error flag (x = 1 ..7) |
| [26] | [[DMA1_ISR.HTIF7|HTIF7]] | read-only | Channel x half transfer flag (x = 1 ..7) |
| [25] | [[DMA1_ISR.TCIF7|TCIF7]] | read-only | Channel x transfer complete flag (x = 1 ..7) |
| [24] | [[DMA1_ISR.GIF7|GIF7]] | read-only | Channel x global interrupt flag (x = 1 ..7) |
| [23] | [[DMA1_ISR.TEIF6|TEIF6]] | read-only | Channel x transfer error flag (x = 1 ..7) |
| [22] | [[DMA1_ISR.HTIF6|HTIF6]] | read-only | Channel x half transfer flag (x = 1 ..7) |
| [21] | [[DMA1_ISR.TCIF6|TCIF6]] | read-only | Channel x transfer complete flag (x = 1 ..7) |
| [20] | [[DMA1_ISR.GIF6|GIF6]] | read-only | Channel x global interrupt flag (x = 1 ..7) |
| [19] | [[DMA1_ISR.TEIF5|TEIF5]] | read-only | Channel x transfer error flag (x = 1 ..7) |
| [18] | [[DMA1_ISR.HTIF5|HTIF5]] | read-only | Channel x half transfer flag (x = 1 ..7) |
| [17] | [[DMA1_ISR.TCIF5|TCIF5]] | read-only | Channel x transfer complete flag (x = 1 ..7) |
| [16] | [[DMA1_ISR.GIF5|GIF5]] | read-only | Channel x global interrupt flag (x = 1 ..7) |
| [15] | [[DMA1_ISR.TEIF4|TEIF4]] | read-only | Channel x transfer error flag (x = 1 ..7) |
| [14] | [[DMA1_ISR.HTIF4|HTIF4]] | read-only | Channel x half transfer flag (x = 1 ..7) |
| [13] | [[DMA1_ISR.TCIF4|TCIF4]] | read-only | Channel x transfer complete flag (x = 1 ..7) |
| [12] | [[DMA1_ISR.GIF4|GIF4]] | read-only | Channel x global interrupt flag (x = 1 ..7) |
| [11] | [[DMA1_ISR.TEIF3|TEIF3]] | read-only | Channel x transfer error flag (x = 1 ..7) |
| [10] | [[DMA1_ISR.HTIF3|HTIF3]] | read-only | Channel x half transfer flag (x = 1 ..7) |
| [9] | [[DMA1_ISR.TCIF3|TCIF3]] | read-only | Channel x transfer complete flag (x = 1 ..7) |
| [8] | [[DMA1_ISR.GIF3|GIF3]] | read-only | Channel x global interrupt flag (x = 1 ..7) |
| [7] | [[DMA1_ISR.TEIF2|TEIF2]] | read-only | Channel x transfer error flag (x = 1 ..7) |
| [6] | [[DMA1_ISR.HTIF2|HTIF2]] | read-only | Channel x half transfer flag (x = 1 ..7) |
| [5] | [[DMA1_ISR.TCIF2|TCIF2]] | read-only | Channel x transfer complete flag (x = 1 ..7) |
| [4] | [[DMA1_ISR.GIF2|GIF2]] | read-only | Channel x global interrupt flag (x = 1 ..7) |
| [3] | [[DMA1_ISR.TEIF1|TEIF1]] | read-only | Channel x transfer error flag (x = 1 ..7) |
| [2] | [[DMA1_ISR.HTIF1|HTIF1]] | read-only | Channel x half transfer flag (x = 1 ..7) |
| [1] | [[DMA1_ISR.TCIF1|TCIF1]] | read-only | Channel x transfer complete flag (x = 1 ..7) |
| [0] | [[DMA1_ISR.GIF1|GIF1]] | read-only | Channel x global interrupt flag (x = 1 ..7) |

## Driver functions that use it
[[LL_DMA_IsActiveFlag_GI1]], [[LL_DMA_IsActiveFlag_GI2]], [[LL_DMA_IsActiveFlag_GI3]], [[LL_DMA_IsActiveFlag_GI4]], [[LL_DMA_IsActiveFlag_GI5]], [[LL_DMA_IsActiveFlag_GI6]], [[LL_DMA_IsActiveFlag_GI7]], [[LL_DMA_IsActiveFlag_HT1]], [[LL_DMA_IsActiveFlag_HT2]], [[LL_DMA_IsActiveFlag_HT3]], [[LL_DMA_IsActiveFlag_HT4]], [[LL_DMA_IsActiveFlag_HT5]], [[LL_DMA_IsActiveFlag_HT6]], [[LL_DMA_IsActiveFlag_HT7]], [[LL_DMA_IsActiveFlag_TC1]], [[LL_DMA_IsActiveFlag_TC2]], [[LL_DMA_IsActiveFlag_TC3]], [[LL_DMA_IsActiveFlag_TC4]], [[LL_DMA_IsActiveFlag_TC5]], [[LL_DMA_IsActiveFlag_TC6]], [[LL_DMA_IsActiveFlag_TC7]], [[LL_DMA_IsActiveFlag_TE1]], [[LL_DMA_IsActiveFlag_TE2]], [[LL_DMA_IsActiveFlag_TE3]], [[LL_DMA_IsActiveFlag_TE4]], [[LL_DMA_IsActiveFlag_TE5]], [[LL_DMA_IsActiveFlag_TE6]], [[LL_DMA_IsActiveFlag_TE7]]

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
