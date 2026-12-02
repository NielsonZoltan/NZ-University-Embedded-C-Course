---
tags: [reference, register, stm32l412, dma]
status: stub
gen: cbafb8ad3b5d
---
# DMA1_CMAR1

**channel x memory address register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x014` |
| Address | DMA1: `0x40020014`, DMA2: `0x40020414` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[DMA1_CMAR1.MA|MA]] | read-write | Memory address |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
