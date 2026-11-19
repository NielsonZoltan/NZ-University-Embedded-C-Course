---
tags: [reference, register, stm32l412, dma]
status: stub
gen: 3bce2170e898
---
# DMA1_CNDTR4

**channel x number of data register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x048` |
| Address | DMA1: `0x40020048`, DMA2: `0x40020448` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[DMA1_CNDTR4.NDT|NDT]] | read-write | Number of data to transfer |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
