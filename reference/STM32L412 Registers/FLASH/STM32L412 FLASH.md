---
tags: [reference, peripheral, stm32l412, flash]
status: stub
gen: 52260c8dfd9c
---
# STM32L412 FLASH

**Flash** (FLASH)

| | |
|---|---|
| Base address | `0x40022000` |
| Group | Flash |
| Interrupts | [[FLASH_IRQn]] |
| In C (CMSIS) | `FLASH->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[FLASH_ACR|ACR]] | Access control register | `0x00000600` |
| `+0x004` | [[FLASH_PDKEYR|PDKEYR]] | Power down key register | `0x00000000` |
| `+0x008` | [[FLASH_KEYR|KEYR]] | Flash key register | `0x00000000` |
| `+0x00C` | [[FLASH_OPTKEYR|OPTKEYR]] | Option byte key register | `0x00000000` |
| `+0x010` | [[FLASH_SR|SR]] | Status register | `0x00000000` |
| `+0x014` | [[FLASH_CR|CR]] | Flash control register | `0xC0000000` |
| `+0x018` | [[FLASH_ECCR|ECCR]] | Flash ECC register | `0x00000000` |
| `+0x020` | [[FLASH_OPTR|OPTR]] | Flash option register | `0x00000000` |
| `+0x024` | [[FLASH_PCROP1SR|PCROP1SR]] | Flash Bank 1 PCROP Start address register | `0xFFFF0000` |
| `+0x028` | [[FLASH_PCROP1ER|PCROP1ER]] | Flash Bank 1 PCROP End address register | `0x0FFF0000` |
| `+0x02C` | [[FLASH_WRP1AR|WRP1AR]] | Flash Bank 1 WRP area A address register | `0xFF00FF00` |
| `+0x030` | [[FLASH_WRP1BR|WRP1BR]] | Flash Bank 1 WRP area B address register | `0xFF00FF00` |

## Related
- [[STM32L412 Register Map]]
- [[Flash Memory Interface]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
