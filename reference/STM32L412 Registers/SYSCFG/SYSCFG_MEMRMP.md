---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: 2ab4f90fb198
---
# SYSCFG_MEMRMP

**memory remap register**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x000` |
| Address | SYSCFG: `0x40010000` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `SYSCFG->MEMRMP` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [2:0] | [[SYSCFG_MEMRMP.MEM_MODE|MEM_MODE]] | read-write | Memory mapping selection |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
