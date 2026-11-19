---
tags: [reference, register, stm32l412, flash]
status: stub
gen: d33793a57cf4
---
# FLASH_WRP1AR

**Flash Bank 1 WRP area A address register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x02C` |
| Address | FLASH: `0x4002202C` |
| Reset value | `0xFF00FF00` |
| Access | read-write |
| In C (CMSIS) | `FLASH->WRP1AR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23:16] | [[FLASH_WRP1AR.WRP1A_END|WRP1A_END]] | read-write | WRP first area A end offset |
| [7:0] | [[FLASH_WRP1AR.WRP1A_STRT|WRP1A_STRT]] | read-write | WRP first area A start offset |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
