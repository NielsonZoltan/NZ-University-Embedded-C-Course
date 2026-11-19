---
tags: [reference, register, stm32l412, spi]
status: stub
gen: 7df94ec8e2ec
---
# SPI1_CR1

**control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 SPI1|SPI1]] |
| Offset | `0x000` |
| Address | SPI1: `0x40013000`, SPI2: `0x40003800` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `SPI1->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[SPI1_CR1.BIDIMODE|BIDIMODE]] | read-write | Bidirectional data mode enable |
| [14] | [[SPI1_CR1.BIDIOE|BIDIOE]] | read-write | Output enable in bidirectional mode |
| [13] | [[SPI1_CR1.CRCEN|CRCEN]] | read-write | Hardware CRC calculation enable |
| [12] | [[SPI1_CR1.CRCNEXT|CRCNEXT]] | read-write | CRC transfer next |
| [11] | [[SPI1_CR1.DFF|DFF]] | read-write | Data frame format |
| [10] | [[SPI1_CR1.RXONLY|RXONLY]] | read-write | Receive only |
| [9] | [[SPI1_CR1.SSM|SSM]] | read-write | Software slave management |
| [8] | [[SPI1_CR1.SSI|SSI]] | read-write | Internal slave select |
| [7] | [[SPI1_CR1.LSBFIRST|LSBFIRST]] | read-write | Frame format |
| [6] | [[SPI1_CR1.SPE|SPE]] | read-write | SPI enable |
| [5:3] | [[SPI1_CR1.BR|BR]] | read-write | Baud rate control |
| [2] | [[SPI1_CR1.MSTR|MSTR]] | read-write | Master selection |
| [1] | [[SPI1_CR1.CPOL|CPOL]] | read-write | Clock polarity |
| [0] | [[SPI1_CR1.CPHA|CPHA]] | read-write | Clock phase |

## Driver functions that use it
[[LL_SPI_Disable]], [[LL_SPI_DisableCRC]], [[LL_SPI_Enable]], [[LL_SPI_EnableCRC]], [[LL_SPI_GetBaudRatePrescaler]], [[LL_SPI_GetCRCWidth]], [[LL_SPI_GetClockPhase]], [[LL_SPI_GetClockPolarity]], [[LL_SPI_GetMode]], [[LL_SPI_GetTransferBitOrder]], [[LL_SPI_GetTransferDirection]], [[LL_SPI_IsEnabled]], [[LL_SPI_IsEnabledCRC]], [[LL_SPI_SetBaudRatePrescaler]], [[LL_SPI_SetCRCNext]], [[LL_SPI_SetCRCWidth]], [[LL_SPI_SetClockPhase]], [[LL_SPI_SetClockPolarity]], [[LL_SPI_SetMode]], [[LL_SPI_SetTransferBitOrder]], [[LL_SPI_SetTransferDirection]]

## Related
- [[STM32L412 SPI1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
