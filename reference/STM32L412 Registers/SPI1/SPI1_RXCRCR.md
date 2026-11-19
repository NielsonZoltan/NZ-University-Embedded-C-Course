---
tags: [reference, register, stm32l412, spi]
status: stub
gen: 114911b189be
---
# SPI1_RXCRCR

**RX CRC register**

| | |
|---|---|
| Peripheral | [[STM32L412 SPI1|SPI1]] |
| Offset | `0x014` |
| Address | SPI1: `0x40013014`, SPI2: `0x40003814` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `SPI1->RXCRCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[SPI1_RXCRCR.RxCRC|RxCRC]] | read-only | Rx CRC register |

## Driver functions that use it
[[LL_SPI_GetRxCRC]]

## Related
- [[STM32L412 SPI1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
