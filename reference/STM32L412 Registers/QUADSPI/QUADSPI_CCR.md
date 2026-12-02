---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: 0bafa07d5ec6
---
# QUADSPI_CCR

**communication configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x014` |
| Address | QUADSPI: `0xA0001014` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->CCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[QUADSPI_CCR.DDRM|DDRM]] | read-write | Double data rate mode |
| [30] | [[QUADSPI_CCR.DHHC|DHHC]] | read-write | DDR hold |
| [28] | [[QUADSPI_CCR.SIOO|SIOO]] | read-write | Send instruction only once mode |
| [27:26] | [[QUADSPI_CCR.FMODE|FMODE]] | read-write | Functional mode |
| [25:24] | [[QUADSPI_CCR.DMODE|DMODE]] | read-write | Data mode |
| [22:18] | [[QUADSPI_CCR.DCYC|DCYC]] | read-write | Number of dummy cycles |
| [17:16] | [[QUADSPI_CCR.ABSIZE|ABSIZE]] | read-write | Alternate bytes size |
| [15:14] | [[QUADSPI_CCR.ABMODE|ABMODE]] | read-write | Alternate bytes mode |
| [13:12] | [[QUADSPI_CCR.ADSIZE|ADSIZE]] | read-write | Address size |
| [11:10] | [[QUADSPI_CCR.ADMODE|ADMODE]] | read-write | Address mode |
| [9:8] | [[QUADSPI_CCR.IMODE|IMODE]] | read-write | Instruction mode |
| [7:0] | [[QUADSPI_CCR.INSTRUCTION|INSTRUCTION]] | read-write | Instruction |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
