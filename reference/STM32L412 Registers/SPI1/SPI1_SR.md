---
tags: [reference, register, stm32l412, spi]
status: stub
gen: e89eba7215dc
---
# SPI1_SR

**status register**

| | |
|---|---|
| Peripheral | [[STM32L412 SPI1|SPI1]] |
| Offset | `0x008` |
| Address | SPI1: `0x40013008`, SPI2: `0x40003808` |
| Reset value | `0x00000002` |
| In C (CMSIS) | `SPI1->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12:11] | [[SPI1_SR.FTLVL|FTLVL]] | read-only | FIFO transmission level |
| [10:9] | [[SPI1_SR.FRLVL|FRLVL]] | read-only | FIFO reception level |
| [8] | [[SPI1_SR.TIFRFE|TIFRFE]] | read-only | TI frame format error |
| [7] | [[SPI1_SR.BSY|BSY]] | read-only | Busy flag |
| [6] | [[SPI1_SR.OVR|OVR]] | read-only | Overrun flag |
| [5] | [[SPI1_SR.MODF|MODF]] | read-only | Mode fault |
| [4] | [[SPI1_SR.CRCERR|CRCERR]] | read-write | CRC error flag |
| [1] | [[SPI1_SR.TXE|TXE]] | read-only | Transmit buffer empty |
| [0] | [[SPI1_SR.RXNE|RXNE]] | read-only | Receive buffer not empty |

## Driver functions that use it
[[LL_SPI_ClearFlag_CRCERR]], [[LL_SPI_ClearFlag_FRE]], [[LL_SPI_ClearFlag_MODF]], [[LL_SPI_ClearFlag_OVR]], [[LL_SPI_GetRxFIFOLevel]], [[LL_SPI_GetTxFIFOLevel]], [[LL_SPI_IsActiveFlag_BSY]], [[LL_SPI_IsActiveFlag_CRCERR]], [[LL_SPI_IsActiveFlag_FRE]], [[LL_SPI_IsActiveFlag_MODF]], [[LL_SPI_IsActiveFlag_OVR]], [[LL_SPI_IsActiveFlag_RXNE]], [[LL_SPI_IsActiveFlag_TXE]]

## Related
- [[STM32L412 SPI1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
