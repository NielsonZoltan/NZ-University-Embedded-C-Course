---
tags: [reference, register, stm32l412, flash]
status: stub
gen: fb01eade52bf
---
# FLASH_ACR

**Access control register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x000` |
| Address | FLASH: `0x40022000` |
| Reset value | `0x00000600` |
| Access | read-write |
| In C (CMSIS) | `FLASH->ACR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [14] | [[FLASH_ACR.SLEEP_PD|SLEEP_PD]] | read-write | Flash Power-down mode during Low-power sleep mode |
| [13] | [[FLASH_ACR.RUN_PD|RUN_PD]] | read-write | Flash Power-down mode during Low-power run mode |
| [12] | [[FLASH_ACR.DCRST|DCRST]] | read-write | Data cache reset |
| [11] | [[FLASH_ACR.ICRST|ICRST]] | read-write | Instruction cache reset |
| [10] | [[FLASH_ACR.DCEN|DCEN]] | read-write | Data cache enable |
| [9] | [[FLASH_ACR.ICEN|ICEN]] | read-write | Instruction cache enable |
| [8] | [[FLASH_ACR.PRFTEN|PRFTEN]] | read-write | Prefetch enable |
| [2:0] | [[FLASH_ACR.LATENCY|LATENCY]] | read-write | Latency |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
