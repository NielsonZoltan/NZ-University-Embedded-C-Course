---
tags: [reference, register, stm32l412, dma]
status: stub
gen: e4198ccb3603
---
# DMA1_CNDTR6

**channel x number of data register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x070` |
| Address | DMA1: `0x40020070`, DMA2: `0x40020470` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[DMA1_CNDTR6.NDT|NDT]] | read-write | Number of data to transfer |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
