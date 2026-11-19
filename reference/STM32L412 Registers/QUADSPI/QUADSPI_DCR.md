---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: d2821ea36dee
---
# QUADSPI_DCR

**device configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x004` |
| Address | QUADSPI: `0xA0001004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->DCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [20:16] | [[QUADSPI_DCR.FSIZE|FSIZE]] | read-write | FLASH memory size |
| [10:8] | [[QUADSPI_DCR.CSHT|CSHT]] | read-write | Chip select high time |
| [0] | [[QUADSPI_DCR.CKMODE|CKMODE]] | read-write | Mode 0 / mode 3 |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
