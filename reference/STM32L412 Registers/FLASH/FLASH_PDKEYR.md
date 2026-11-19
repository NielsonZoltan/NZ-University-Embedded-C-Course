---
tags: [reference, register, stm32l412, flash]
status: stub
gen: 20a36540add6
---
# FLASH_PDKEYR

**Power down key register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x004` |
| Address | FLASH: `0x40022004` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `FLASH->PDKEYR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[FLASH_PDKEYR.PDKEYR|PDKEYR]] | write-only | RUN_PD in FLASH_ACR key |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
