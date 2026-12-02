---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: d97a31ee6bb7
---
# QUADSPI_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x008` |
| Address | QUADSPI: `0xA0001008` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `QUADSPI->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12:8] | [[QUADSPI_SR.FLEVEL|FLEVEL]] | read-only | FIFO level |
| [5] | [[QUADSPI_SR.BUSY|BUSY]] | read-only | Busy |
| [4] | [[QUADSPI_SR.TOF|TOF]] | read-only | Timeout flag |
| [3] | [[QUADSPI_SR.SMF|SMF]] | read-only | Status match flag |
| [2] | [[QUADSPI_SR.FTF|FTF]] | read-only | FIFO threshold flag |
| [1] | [[QUADSPI_SR.TCF|TCF]] | read-only | Transfer complete flag |
| [0] | [[QUADSPI_SR.TEF|TEF]] | read-only | Transfer error flag |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
