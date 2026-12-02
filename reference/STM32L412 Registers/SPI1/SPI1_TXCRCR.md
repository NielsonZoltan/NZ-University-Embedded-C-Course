---
tags: [reference, register, stm32l412, spi]
status: stub
gen: 7d9f8148756f
---
# SPI1_TXCRCR

**TX CRC register**

| | |
|---|---|
| Peripheral | [[STM32L412 SPI1|SPI1]] |
| Offset | `0x018` |
| Address | SPI1: `0x40013018`, SPI2: `0x40003818` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `SPI1->TXCRCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[SPI1_TXCRCR.TxCRC|TxCRC]] | read-only | Tx CRC register |

## Driver functions that use it
[[LL_SPI_GetTxCRC]]

## Related
- [[STM32L412 SPI1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
