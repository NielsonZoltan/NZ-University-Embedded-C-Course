---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: 05f869d198eb
---
# SYSCFG_CFGR2

**CFGR2**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x01C` |
| Address | SYSCFG: `0x4001001C` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `SYSCFG->CFGR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[SYSCFG_CFGR2.SPF|SPF]] | read-write | SRAM2 parity error flag |
| [3] | [[SYSCFG_CFGR2.ECCL|ECCL]] | write-only | ECC Lock |
| [2] | [[SYSCFG_CFGR2.PVDL|PVDL]] | write-only | PVD lock enable bit |
| [1] | [[SYSCFG_CFGR2.SPL|SPL]] | write-only | SRAM2 parity lock bit |
| [0] | [[SYSCFG_CFGR2.CLL|CLL]] | write-only | LOCKUP (Hardfault) output enable bit |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
