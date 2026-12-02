---
tags: [reference, register, stm32l412, dma]
status: stub
gen: 3f36bdcdb916
---
# DMA1_CSELR

**channel selection register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x0A8` |
| Address | DMA1: `0x400200A8`, DMA2: `0x400204A8` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [27:24] | [[DMA1_CSELR.C7S|C7S]] | read-write | DMA channel 7 selection |
| [23:20] | [[DMA1_CSELR.C6S|C6S]] | read-write | DMA channel 6 selection |
| [19:16] | [[DMA1_CSELR.C5S|C5S]] | read-write | DMA channel 5 selection |
| [15:12] | [[DMA1_CSELR.C4S|C4S]] | read-write | DMA channel 4 selection |
| [11:8] | [[DMA1_CSELR.C3S|C3S]] | read-write | DMA channel 3 selection |
| [7:4] | [[DMA1_CSELR.C2S|C2S]] | read-write | DMA channel 2 selection |
| [3:0] | [[DMA1_CSELR.C1S|C1S]] | read-write | DMA channel 1 selection |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
