---
tags: [reference, register, stm32l412, spi]
status: stub
gen: ffbe93d8da10
---
# SPI1_CRCPR

**CRC polynomial register**

| | |
|---|---|
| Peripheral | [[STM32L412 SPI1|SPI1]] |
| Offset | `0x010` |
| Address | SPI1: `0x40013010`, SPI2: `0x40003810` |
| Reset value | `0x00000007` |
| Access | read-write |
| In C (CMSIS) | `SPI1->CRCPR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[SPI1_CRCPR.CRCPOLY|CRCPOLY]] | read-write | CRC polynomial register |

## Driver functions that use it
[[LL_SPI_GetCRCPolynomial]], [[LL_SPI_SetCRCPolynomial]]

## Related
- [[STM32L412 SPI1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
