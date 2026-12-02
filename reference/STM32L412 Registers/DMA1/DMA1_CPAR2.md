---
tags: [reference, register, stm32l412, dma]
status: stub
gen: 4f3a48044d90
---
# DMA1_CPAR2

**channel x peripheral address register**

| | |
|---|---|
| Peripheral | [[STM32L412 DMA1|DMA1]] |
| Offset | `0x024` |
| Address | DMA1: `0x40020024`, DMA2: `0x40020424` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[DMA1_CPAR2.PA|PA]] | read-write | Peripheral address |

## Related
- [[STM32L412 DMA1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
