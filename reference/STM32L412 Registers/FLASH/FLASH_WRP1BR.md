---
tags: [reference, register, stm32l412, flash]
status: stub
gen: 7f1446642de6
---
# FLASH_WRP1BR

**Flash Bank 1 WRP area B address register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x030` |
| Address | FLASH: `0x40022030` |
| Reset value | `0xFF00FF00` |
| Access | read-write |
| In C (CMSIS) | `FLASH->WRP1BR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23:16] | [[FLASH_WRP1BR.WRP1B_END|WRP1B_END]] | read-write | Bank 1 WRP second area B end offset |
| [7:0] | [[FLASH_WRP1BR.WRP1B_STRT|WRP1B_STRT]] | read-write | Bank 1 WRP second area B start offset |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
