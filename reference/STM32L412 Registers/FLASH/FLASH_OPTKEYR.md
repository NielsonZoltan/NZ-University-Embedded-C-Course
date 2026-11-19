---
tags: [reference, register, stm32l412, flash]
status: stub
gen: dab035f5061c
---
# FLASH_OPTKEYR

**Option byte key register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x00C` |
| Address | FLASH: `0x4002200C` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `FLASH->OPTKEYR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[FLASH_OPTKEYR.OPTKEYR|OPTKEYR]] | write-only | Option byte key |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
