---
tags: [reference, register, stm32l412, flash]
status: stub
gen: 3aea72b91bad
---
# FLASH_PCROP1ER

**Flash Bank 1 PCROP End address register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x028` |
| Address | FLASH: `0x40022028` |
| Reset value | `0x0FFF0000` |
| Access | read-write |
| In C (CMSIS) | `FLASH->PCROP1ER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[FLASH_PCROP1ER.PCROP_RDP|PCROP_RDP]] | read-write | PCROP area preserved when RDP level decreased |
| [15:0] | [[FLASH_PCROP1ER.PCROP1_END|PCROP1_END]] | read-write | Bank 1 PCROP area end offset |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
