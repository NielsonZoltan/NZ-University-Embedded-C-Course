---
tags: [reference, register, stm32l412, dma]
status: stub
gen: 6b22f0fc6e9a
---
# DMA1_CNDTR5

**channel x number of data register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x05C` |
| Address | DMA1: `0x4002005C`, DMA2: `0x4002045C` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[DMA1_CNDTR5.NDT|NDT]] | read-write | Number of data to transfer |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
