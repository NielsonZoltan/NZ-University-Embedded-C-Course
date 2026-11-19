---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: bbc23429f7ac
---
# QUADSPI_FCR

**flag clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x00C` |
| Address | QUADSPI: `0xA000100C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->FCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [4] | [[QUADSPI_FCR.CTOF|CTOF]] | read-write | Clear timeout flag |
| [3] | [[QUADSPI_FCR.CSMF|CSMF]] | read-write | Clear status match flag |
| [1] | [[QUADSPI_FCR.CTCF|CTCF]] | read-write | Clear transfer complete flag |
| [0] | [[QUADSPI_FCR.CTEF|CTEF]] | read-write | Clear transfer error flag |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
