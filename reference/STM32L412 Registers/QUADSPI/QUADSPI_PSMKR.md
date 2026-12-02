---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: 199798e1bc0a
---
# QUADSPI_PSMKR

**polling status mask register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x024` |
| Address | QUADSPI: `0xA0001024` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->PSMKR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[QUADSPI_PSMKR.MASK|MASK]] | read-write | Status mask |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
