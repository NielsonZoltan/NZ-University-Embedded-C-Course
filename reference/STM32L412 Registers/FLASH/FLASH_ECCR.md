---
tags: [reference, register, stm32l412, flash]
status: stub
gen: e96e0cccc688
---
# FLASH_ECCR

**Flash ECC register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x018` |
| Address | FLASH: `0x40022018` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `FLASH->ECCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[FLASH_ECCR.ECCD|ECCD]] | read-write | ECC detection |
| [30] | [[FLASH_ECCR.ECCC|ECCC]] | read-write | ECC correction |
| [24] | [[FLASH_ECCR.ECCIE|ECCIE]] | read-write | ECC correction interrupt enable |
| [20] | [[FLASH_ECCR.SYSF_ECC|SYSF_ECC]] | read-only | System Flash ECC fail |
| [19] | [[FLASH_ECCR.BK_ECC|BK_ECC]] | read-only | ECC fail bank |
| [18:0] | [[FLASH_ECCR.ADDR_ECC|ADDR_ECC]] | read-only | ECC fail address |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
