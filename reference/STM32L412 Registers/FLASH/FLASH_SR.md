---
tags: [reference, register, stm32l412, flash]
status: stub
gen: 4b2fff612cfe
---
# FLASH_SR

**Status register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x010` |
| Address | FLASH: `0x40022010` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `FLASH->SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[FLASH_SR.BSY|BSY]] | read-only | Busy |
| [15] | [[FLASH_SR.OPTVERR|OPTVERR]] | read-write | Option validity error |
| [14] | [[FLASH_SR.RDERR|RDERR]] | read-write | PCROP read error |
| [9] | [[FLASH_SR.FASTERR|FASTERR]] | read-write | Fast programming error |
| [8] | [[FLASH_SR.MISERR|MISERR]] | read-write | Fast programming data miss error |
| [7] | [[FLASH_SR.PGSERR|PGSERR]] | read-write | Programming sequence error |
| [6] | [[FLASH_SR.SIZERR|SIZERR]] | read-write | Size error |
| [5] | [[FLASH_SR.PGAERR|PGAERR]] | read-write | Programming alignment error |
| [4] | [[FLASH_SR.WRPERR|WRPERR]] | read-write | Write protected error |
| [3] | [[FLASH_SR.PROGERR|PROGERR]] | read-write | Programming error |
| [1] | [[FLASH_SR.OPERR|OPERR]] | read-write | Operation error |
| [0] | [[FLASH_SR.EOP|EOP]] | read-write | End of operation |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
