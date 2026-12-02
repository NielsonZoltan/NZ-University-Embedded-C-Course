---
tags: [reference, register, stm32l412, flash]
status: stub
gen: b5830c4d944c
---
# FLASH_PCROP1SR

**Flash Bank 1 PCROP Start address register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x024` |
| Address | FLASH: `0x40022024` |
| Reset value | `0xFFFF0000` |
| Access | read-write |
| In C (CMSIS) | `FLASH->PCROP1SR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:0] | [[FLASH_PCROP1SR.PCROP1_STRT|PCROP1_STRT]] | read-write | Bank 1 PCROP area start offset |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
