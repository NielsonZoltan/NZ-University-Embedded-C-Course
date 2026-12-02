---
tags: [reference, register, stm32l412, spi]
status: stub
gen: 031a7951e6f5
---
# SPI1_CR2

**control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 SPI1|SPI1]] |
| Offset | `0x004` |
| Address | SPI1: `0x40013004`, SPI2: `0x40003804` |
| Reset value | `0x00000700` |
| Access | read-write |
| In C (CMSIS) | `SPI1->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[SPI1_CR2.LDMA_TX|LDMA_TX]] | read-write | Last DMA transfer for transmission |
| [13] | [[SPI1_CR2.LDMA_RX|LDMA_RX]] | read-write | Last DMA transfer for reception |
| [12] | [[SPI1_CR2.FRXTH|FRXTH]] | read-write | FIFO reception threshold |
| [11:8] | [[SPI1_CR2.DS|DS]] | read-write | Data size |
| [7] | [[SPI1_CR2.TXEIE|TXEIE]] | read-write | Tx buffer empty interrupt enable |
| [6] | [[SPI1_CR2.RXNEIE|RXNEIE]] | read-write | RX buffer not empty interrupt enable |
| [5] | [[SPI1_CR2.ERRIE|ERRIE]] | read-write | Error interrupt enable |
| [4] | [[SPI1_CR2.FRF|FRF]] | read-write | Frame format |
| [3] | [[SPI1_CR2.NSSP|NSSP]] | read-write | NSS pulse management |
| [2] | [[SPI1_CR2.SSOE|SSOE]] | read-write | SS output enable |
| [1] | [[SPI1_CR2.TXDMAEN|TXDMAEN]] | read-write | Tx buffer DMA enable |
| [0] | [[SPI1_CR2.RXDMAEN|RXDMAEN]] | read-write | Rx buffer DMA enable |

## Driver functions that use it
[[LL_SPI_DisableDMAReq_RX]], [[LL_SPI_DisableDMAReq_TX]], [[LL_SPI_DisableIT_ERR]], [[LL_SPI_DisableIT_RXNE]], [[LL_SPI_DisableIT_TXE]], [[LL_SPI_DisableNSSPulseMgt]], [[LL_SPI_EnableDMAReq_RX]], [[LL_SPI_EnableDMAReq_TX]], [[LL_SPI_EnableIT_ERR]], [[LL_SPI_EnableIT_RXNE]], [[LL_SPI_EnableIT_TXE]], [[LL_SPI_EnableNSSPulseMgt]], [[LL_SPI_GetDMAParity_RX]], [[LL_SPI_GetDMAParity_TX]], [[LL_SPI_GetDataWidth]], [[LL_SPI_GetNSSMode]], [[LL_SPI_GetRxFIFOThreshold]], [[LL_SPI_GetStandard]], [[LL_SPI_IsEnabledDMAReq_RX]], [[LL_SPI_IsEnabledDMAReq_TX]], [[LL_SPI_IsEnabledIT_ERR]], [[LL_SPI_IsEnabledIT_RXNE]], [[LL_SPI_IsEnabledIT_TXE]], [[LL_SPI_IsEnabledNSSPulse]], [[LL_SPI_SetDMAParity_RX]], [[LL_SPI_SetDMAParity_TX]], [[LL_SPI_SetDataWidth]], [[LL_SPI_SetNSSMode]], [[LL_SPI_SetRxFIFOThreshold]], [[LL_SPI_SetStandard]]

## Related
- [[STM32L412 SPI1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
