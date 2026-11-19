---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: ec19a316b85c
---
# SYSCFG_SKR

**SKR**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x024` |
| Address | SYSCFG: `0x40010024` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `SYSCFG->SKR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[SYSCFG_SKR.KEY|KEY]] | write-only | SRAM2 write protection key for software erase |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
