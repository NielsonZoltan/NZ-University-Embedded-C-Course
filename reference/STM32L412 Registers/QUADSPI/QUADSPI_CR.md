---
tags: [reference, register, stm32l412, quadspi]
status: stub
gen: a86059964b97
---
# QUADSPI_CR

**control register**

| | |
|---|---|
| Peripheral | [[STM32L412 QUADSPI|QUADSPI]] |
| Offset | `0x000` |
| Address | QUADSPI: `0xA0001000` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `QUADSPI->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:24] | [[QUADSPI_CR.PRESCALER|PRESCALER]] | read-write | Clock prescaler |
| [23] | [[QUADSPI_CR.PMM|PMM]] | read-write | Polling match mode |
| [22] | [[QUADSPI_CR.APMS|APMS]] | read-write | Automatic poll mode stop |
| [20] | [[QUADSPI_CR.TOIE|TOIE]] | read-write | TimeOut interrupt enable |
| [19] | [[QUADSPI_CR.SMIE|SMIE]] | read-write | Status match interrupt enable |
| [18] | [[QUADSPI_CR.FTIE|FTIE]] | read-write | FIFO threshold interrupt enable |
| [17] | [[QUADSPI_CR.TCIE|TCIE]] | read-write | Transfer complete interrupt enable |
| [16] | [[QUADSPI_CR.TEIE|TEIE]] | read-write | Transfer error interrupt enable |
| [11:8] | [[QUADSPI_CR.FTHRES|FTHRES]] | read-write | FIFO threshold level |
| [7] | [[QUADSPI_CR.FSEL|FSEL]] | read-write | Flash memory selection |
| [6] | [[QUADSPI_CR.DFM|DFM]] | read-write | Dual-flash mode |
| [4] | [[QUADSPI_CR.SSHIFT|SSHIFT]] | read-write | Sample shift |
| [3] | [[QUADSPI_CR.TCEN|TCEN]] | read-write | Timeout counter enable |
| [2] | [[QUADSPI_CR.DMAEN|DMAEN]] | read-write | DMA enable |
| [1] | [[QUADSPI_CR.ABORT|ABORT]] | read-write | Abort request |
| [0] | [[QUADSPI_CR.EN|EN]] | read-write | Enable |

## Related
- [[STM32L412 QUADSPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
