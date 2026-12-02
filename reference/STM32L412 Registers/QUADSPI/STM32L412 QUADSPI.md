---
tags: [reference, peripheral, stm32l412, quadspi]
status: stub
gen: 4a83407974e7
---
# STM32L412 QUADSPI

**QuadSPI interface** (QUADSPI)

| | |
|---|---|
| Base address | `0xA0001000` |
| Group | QUADSPI |
| Interrupts | [[USART2_IRQn]] |
| In C (CMSIS) | `QUADSPI->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[QUADSPI_CR|CR]] | control register | `0x00000000` |
| `+0x004` | [[QUADSPI_DCR|DCR]] | device configuration register | `0x00000000` |
| `+0x008` | [[QUADSPI_SR|SR]] | status register | `0x00000000` |
| `+0x00C` | [[QUADSPI_FCR|FCR]] | flag clear register | `0x00000000` |
| `+0x010` | [[QUADSPI_DLR|DLR]] | data length register | `0x00000000` |
| `+0x014` | [[QUADSPI_CCR|CCR]] | communication configuration register | `0x00000000` |
| `+0x018` | [[QUADSPI_AR|AR]] | address register | `0x00000000` |
| `+0x01C` | [[QUADSPI_ABR|ABR]] | ABR | `0x00000000` |
| `+0x020` | [[QUADSPI_DR|DR]] | data register | `0x00000000` |
| `+0x024` | [[QUADSPI_PSMKR|PSMKR]] | polling status mask register | `0x00000000` |
| `+0x028` | [[QUADSPI_PSMAR|PSMAR]] | polling status match register | `0x00000000` |
| `+0x02C` | [[QUADSPI_PIR|PIR]] | polling interval register | `0x00000000` |
| `+0x030` | [[QUADSPI_LPTR|LPTR]] | low-power timeout register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Quad-SPI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
