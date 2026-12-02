---
tags: [reference, register, stm32l412, spi]
status: stub
gen: 195288f4f8db
---
# SPI1_DR

**data register**

| | |
|---|---|
| Peripheral | [[STM32L412 SPI1|SPI1]] |
| Offset | `0x00C` |
| Address | SPI1: `0x4001300C`, SPI2: `0x4000380C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `SPI1->DR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[SPI1_DR.DR|DR]] | read-write | Data register |

## Driver functions that use it
[[LL_SPI_DMA_GetRegAddr]], [[LL_SPI_ReceiveData16]], [[LL_SPI_ReceiveData8]], [[LL_SPI_TransmitData16]], [[LL_SPI_TransmitData8]]

## Related
- [[STM32L412 SPI1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
