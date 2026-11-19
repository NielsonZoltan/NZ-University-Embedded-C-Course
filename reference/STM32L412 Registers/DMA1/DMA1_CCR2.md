---
tags: [reference, register, stm32l412, dma]
status: stub
gen: 6c538afcdfec
---
# DMA1_CCR2

**channel x configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x01C` |
| Address | DMA1: `0x4002001C`, DMA2: `0x4002041C` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[DMA1_CCR2.MEM2MEM|MEM2MEM]] | read-write | Memory to memory mode |
| [13:12] | [[DMA1_CCR2.PL|PL]] | read-write | Channel priority level |
| [11:10] | [[DMA1_CCR2.MSIZE|MSIZE]] | read-write | Memory size |
| [9:8] | [[DMA1_CCR2.PSIZE|PSIZE]] | read-write | Peripheral size |
| [7] | [[DMA1_CCR2.MINC|MINC]] | read-write | Memory increment mode |
| [6] | [[DMA1_CCR2.PINC|PINC]] | read-write | Peripheral increment mode |
| [5] | [[DMA1_CCR2.CIRC|CIRC]] | read-write | Circular mode |
| [4] | [[DMA1_CCR2.DIR|DIR]] | read-write | Data transfer direction |
| [3] | [[DMA1_CCR2.TEIE|TEIE]] | read-write | Transfer error interrupt enable |
| [2] | [[DMA1_CCR2.HTIE|HTIE]] | read-write | Half transfer interrupt enable |
| [1] | [[DMA1_CCR2.TCIE|TCIE]] | read-write | Transfer complete interrupt enable |
| [0] | [[DMA1_CCR2.EN|EN]] | read-write | Channel enable |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
