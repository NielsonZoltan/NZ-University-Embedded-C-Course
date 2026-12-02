---
tags: [reference, register, stm32l412, flash]
status: stub
gen: 78e8c8ff3aa3
---
# FLASH_CR

**Flash control register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x014` |
| Address | FLASH: `0x40022014` |
| Reset value | `0xC0000000` |
| Access | read-write |
| In C (CMSIS) | `FLASH->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[FLASH_CR.LOCK|LOCK]] | read-write | FLASH_CR Lock |
| [30] | [[FLASH_CR.OPTLOCK|OPTLOCK]] | read-write | Options Lock |
| [27] | [[FLASH_CR.OBL_LAUNCH|OBL_LAUNCH]] | read-write | Force the option byte loading |
| [26] | [[FLASH_CR.RDERRIE|RDERRIE]] | read-write | PCROP read error interrupt enable |
| [25] | [[FLASH_CR.ERRIE|ERRIE]] | read-write | Error interrupt enable |
| [24] | [[FLASH_CR.EOPIE|EOPIE]] | read-write | End of operation interrupt enable |
| [18] | [[FLASH_CR.FSTPG|FSTPG]] | read-write | Fast programming |
| [17] | [[FLASH_CR.OPTSTRT|OPTSTRT]] | read-write | Options modification start |
| [16] | [[FLASH_CR.START|START]] | read-write | Start |
| [15] | [[FLASH_CR.MER2|MER2]] | read-write | Bank 2 Mass erase |
| [11] | [[FLASH_CR.BKER|BKER]] | read-write | Bank erase |
| [10:3] | [[FLASH_CR.PNB|PNB]] | read-write | Page number |
| [2] | [[FLASH_CR.MER1|MER1]] | read-write | Bank 1 Mass erase |
| [1] | [[FLASH_CR.PER|PER]] | read-write | Page erase |
| [0] | [[FLASH_CR.PG|PG]] | read-write | Programming |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
