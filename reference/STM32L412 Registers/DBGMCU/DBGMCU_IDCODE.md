---
tags: [reference, register, stm32l412, dbgmcu]
status: stub
gen: 22530a37e0ac
---
# DBGMCU_IDCODE

**DBGMCU_IDCODE**

| | |
|---|---|
| Peripheral | [[STM32L412 DBGMCU|DBGMCU]] |
| Offset | `0x000` |
| Address | DBGMCU: `0xE0042000` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `DBGMCU->IDCODE` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[DBGMCU_IDCODE.REV_ID|REV_ID]] | read-only | Revision identifie |
| [11:0] | [[DBGMCU_IDCODE.DEV_ID|DEV_ID]] | read-only | Device identifier |

## Related
- [[STM32L412 DBGMCU]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
