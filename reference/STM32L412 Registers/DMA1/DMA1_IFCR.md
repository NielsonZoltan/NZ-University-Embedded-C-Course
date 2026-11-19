---
tags: [reference, register, stm32l412, dma]
status: stub
gen: 01732addb910
---
# DMA1_IFCR

**interrupt flag clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x004` |
| Address | DMA1: `0x40020004`, DMA2: `0x40020404` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `DMA1->IFCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [27] | [[DMA1_IFCR.CTEIF7|CTEIF7]] | write-only | Channel x transfer error clear (x = 1 ..7) |
| [26] | [[DMA1_IFCR.CHTIF7|CHTIF7]] | write-only | Channel x half transfer clear (x = 1 ..7) |
| [25] | [[DMA1_IFCR.CTCIF7|CTCIF7]] | write-only | Channel x transfer complete clear (x = 1 ..7) |
| [24] | [[DMA1_IFCR.CGIF7|CGIF7]] | write-only | Channel x global interrupt clear (x = 1 ..7) |
| [23] | [[DMA1_IFCR.CTEIF6|CTEIF6]] | write-only | Channel x transfer error clear (x = 1 ..7) |
| [22] | [[DMA1_IFCR.CHTIF6|CHTIF6]] | write-only | Channel x half transfer clear (x = 1 ..7) |
| [21] | [[DMA1_IFCR.CTCIF6|CTCIF6]] | write-only | Channel x transfer complete clear (x = 1 ..7) |
| [20] | [[DMA1_IFCR.CGIF6|CGIF6]] | write-only | Channel x global interrupt clear (x = 1 ..7) |
| [19] | [[DMA1_IFCR.CTEIF5|CTEIF5]] | write-only | Channel x transfer error clear (x = 1 ..7) |
| [18] | [[DMA1_IFCR.CHTIF5|CHTIF5]] | write-only | Channel x half transfer clear (x = 1 ..7) |
| [17] | [[DMA1_IFCR.CTCIF5|CTCIF5]] | write-only | Channel x transfer complete clear (x = 1 ..7) |
| [16] | [[DMA1_IFCR.CGIF5|CGIF5]] | write-only | Channel x global interrupt clear (x = 1 ..7) |
| [15] | [[DMA1_IFCR.CTEIF4|CTEIF4]] | write-only | Channel x transfer error clear (x = 1 ..7) |
| [14] | [[DMA1_IFCR.CHTIF4|CHTIF4]] | write-only | Channel x half transfer clear (x = 1 ..7) |
| [13] | [[DMA1_IFCR.CTCIF4|CTCIF4]] | write-only | Channel x transfer complete clear (x = 1 ..7) |
| [12] | [[DMA1_IFCR.CGIF4|CGIF4]] | write-only | Channel x global interrupt clear (x = 1 ..7) |
| [11] | [[DMA1_IFCR.CTEIF3|CTEIF3]] | write-only | Channel x transfer error clear (x = 1 ..7) |
| [10] | [[DMA1_IFCR.CHTIF3|CHTIF3]] | write-only | Channel x half transfer clear (x = 1 ..7) |
| [9] | [[DMA1_IFCR.CTCIF3|CTCIF3]] | write-only | Channel x transfer complete clear (x = 1 ..7) |
| [8] | [[DMA1_IFCR.CGIF3|CGIF3]] | write-only | Channel x global interrupt clear (x = 1 ..7) |
| [7] | [[DMA1_IFCR.CTEIF2|CTEIF2]] | write-only | Channel x transfer error clear (x = 1 ..7) |
| [6] | [[DMA1_IFCR.CHTIF2|CHTIF2]] | write-only | Channel x half transfer clear (x = 1 ..7) |
| [5] | [[DMA1_IFCR.CTCIF2|CTCIF2]] | write-only | Channel x transfer complete clear (x = 1 ..7) |
| [4] | [[DMA1_IFCR.CGIF2|CGIF2]] | write-only | Channel x global interrupt clear (x = 1 ..7) |
| [3] | [[DMA1_IFCR.CTEIF1|CTEIF1]] | write-only | Channel x transfer error clear (x = 1 ..7) |
| [2] | [[DMA1_IFCR.CHTIF1|CHTIF1]] | write-only | Channel x half transfer clear (x = 1 ..7) |
| [1] | [[DMA1_IFCR.CTCIF1|CTCIF1]] | write-only | Channel x transfer complete clear (x = 1 ..7) |
| [0] | [[DMA1_IFCR.CGIF1|CGIF1]] | write-only | Channel x global interrupt clear (x = 1 ..7) |

## Driver functions that use it
[[LL_DMA_ClearFlag_GI1]], [[LL_DMA_ClearFlag_GI2]], [[LL_DMA_ClearFlag_GI3]], [[LL_DMA_ClearFlag_GI4]], [[LL_DMA_ClearFlag_GI5]], [[LL_DMA_ClearFlag_GI6]], [[LL_DMA_ClearFlag_GI7]], [[LL_DMA_ClearFlag_HT1]], [[LL_DMA_ClearFlag_HT2]], [[LL_DMA_ClearFlag_HT3]], [[LL_DMA_ClearFlag_HT4]], [[LL_DMA_ClearFlag_HT5]], [[LL_DMA_ClearFlag_HT6]], [[LL_DMA_ClearFlag_HT7]], [[LL_DMA_ClearFlag_TC1]], [[LL_DMA_ClearFlag_TC2]], [[LL_DMA_ClearFlag_TC3]], [[LL_DMA_ClearFlag_TC4]], [[LL_DMA_ClearFlag_TC5]], [[LL_DMA_ClearFlag_TC6]], [[LL_DMA_ClearFlag_TC7]], [[LL_DMA_ClearFlag_TE1]], [[LL_DMA_ClearFlag_TE2]], [[LL_DMA_ClearFlag_TE3]], [[LL_DMA_ClearFlag_TE4]], [[LL_DMA_ClearFlag_TE5]], [[LL_DMA_ClearFlag_TE6]], [[LL_DMA_ClearFlag_TE7]]

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
