---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: fbc159c1d871
---
# SYSCFG_SCSR

**SCSR**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x018` |
| Address | SYSCFG: `0x40010018` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `SYSCFG->SCSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [1] | [[SYSCFG_SCSR.SRAM2BSY|SRAM2BSY]] | read-only | SRAM2 busy by erase operation |
| [0] | [[SYSCFG_SCSR.SRAM2ER|SRAM2ER]] | read-write | SRAM2 Erase |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
