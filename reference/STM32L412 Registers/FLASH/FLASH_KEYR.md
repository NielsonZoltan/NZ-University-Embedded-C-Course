---
tags: [reference, register, stm32l412, flash]
status: stub
gen: f6e0e1f2cbbe
---
# FLASH_KEYR

**Flash key register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x008` |
| Address | FLASH: `0x40022008` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `FLASH->KEYR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[FLASH_KEYR.KEYR|KEYR]] | write-only | KEYR |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
