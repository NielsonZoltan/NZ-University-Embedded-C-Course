---
tags: [reference, register, stm32l412, dma]
status: stub
gen: c01194747748
---
# DMA1_CPAR1

**channel x peripheral address register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x010` |
| Address | DMA1: `0x40020010`, DMA2: `0x40020410` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[DMA1_CPAR1.PA|PA]] | read-write | Peripheral address |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
