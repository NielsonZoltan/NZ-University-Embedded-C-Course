---
tags: [reference, register, stm32l412, flash]
status: stub
gen: 46dfb8f03a4a
---
# FLASH_OPTR

**Flash option register**

| | |
|---|---|
| Peripheral | [[STM32L412 FLASH|FLASH]] |
| Offset | `0x020` |
| Address | FLASH: `0x40022020` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `FLASH->OPTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [27] | [[FLASH_OPTR.nBOOT0|nBOOT0]] | read-write | nBOOT0 option bit |
| [26] | [[FLASH_OPTR.nSWBOOT0|nSWBOOT0]] | read-write | Software BOOT0 |
| [25] | [[FLASH_OPTR.SRAM2_RST|SRAM2_RST]] | read-write | SRAM2 Erase when system reset |
| [24] | [[FLASH_OPTR.SRAM2_PE|SRAM2_PE]] | read-write | SRAM2 parity check enable |
| [23] | [[FLASH_OPTR.nBOOT1|nBOOT1]] | read-write | Boot configuration |
| [19] | [[FLASH_OPTR.WWDG_SW|WWDG_SW]] | read-write | Window watchdog selection |
| [18] | [[FLASH_OPTR.IWDG_STDBY|IWDG_STDBY]] | read-write | Independent watchdog counter freeze in Standby mode |
| [17] | [[FLASH_OPTR.IWDG_STOP|IWDG_STOP]] | read-write | Independent watchdog counter freeze in Stop mode |
| [16] | [[FLASH_OPTR.IWDG_SW|IWDG_SW]] | read-write | Independent watchdog selection |
| [14] | [[FLASH_OPTR.nRST_SHDW|nRST_SHDW]] | read-write | nRST_SHDW |
| [13] | [[FLASH_OPTR.nRST_STDBY|nRST_STDBY]] | read-write | nRST_STDBY |
| [12] | [[FLASH_OPTR.nRST_STOP|nRST_STOP]] | read-write | nRST_STOP |
| [10:8] | [[FLASH_OPTR.BOR_LEV|BOR_LEV]] | read-write | BOR reset Level |
| [7:0] | [[FLASH_OPTR.RDP|RDP]] | read-write | Read protection level |

## Related
- [[STM32L412 FLASH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
