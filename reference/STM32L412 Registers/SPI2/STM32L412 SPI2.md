---
tags: [reference, peripheral, stm32l412, spi]
status: stub
gen: b611b0cbde49
---
# STM32L412 SPI2

**Serial peripheral interface/Inter-IC sound** (SPI2)

| | |
|---|---|
| Base address | `0x40003800` |
| Group | SPI |
| Same registers as | [[STM32L412 SPI1|SPI1]] |
| Interrupts | [[SPI1_IRQn]] |
| In C (CMSIS) | `SPI2->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[SPI1_CR1|CR1]] | control register 1 | `0x00000000` |
| `+0x004` | [[SPI1_CR2|CR2]] | control register 2 | `0x00000700` |
| `+0x008` | [[SPI1_SR|SR]] | status register | `0x00000002` |
| `+0x00C` | [[SPI1_DR|DR]] | data register | `0x00000000` |
| `+0x010` | [[SPI1_CRCPR|CRCPR]] | CRC polynomial register | `0x00000007` |
| `+0x014` | [[SPI1_RXCRCR|RXCRCR]] | RX CRC register | `0x00000000` |
| `+0x018` | [[SPI1_TXCRCR|TXCRCR]] | TX CRC register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[SPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
