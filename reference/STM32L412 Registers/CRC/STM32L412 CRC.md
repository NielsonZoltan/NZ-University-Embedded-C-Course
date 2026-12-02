---
tags: [reference, peripheral, stm32l412, crc]
status: stub
gen: 80939e9b6663
---
# STM32L412 CRC

**Cyclic redundancy check calculation unit** (CRC)

| | |
|---|---|
| Base address | `0x40023000` |
| Group | CRC |
| In C (CMSIS) | `CRC->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[CRC_DR|DR]] | Data register | `0xFFFFFFFF` |
| `+0x004` | [[CRC_IDR|IDR]] | Independent data register | `0x00000000` |
| `+0x008` | [[CRC_CR|CR]] | Control register | `0x00000000` |
| `+0x010` | [[CRC_INIT|INIT]] | Initial CRC value | `0xFFFFFFFF` |
| `+0x014` | [[CRC_POL|POL]] | polynomial | `0x04C11DB7` |

## Related
- [[STM32L412 Register Map]]
- [[CRC Peripheral]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
