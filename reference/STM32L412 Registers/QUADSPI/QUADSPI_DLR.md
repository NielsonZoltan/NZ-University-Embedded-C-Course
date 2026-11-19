---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: 68613cf7a1e3
---
# QUADSPI_DLR

**data length register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x010` |
| Address | QUADSPI: `0xA0001010` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->DLR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[QUADSPI_DLR.DL|DL]] | read-write | Data length |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
