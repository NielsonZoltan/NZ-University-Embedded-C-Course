---
tags: [reference, register, stm32l412, firewall]
status: stub
gen: f7fef5479957
---
# FIREWALL_VDSSA

**Volatile data segment start address**

| | |
|---|---|
| Peripheral | [[STM32L412 FIREWALL|FIREWALL]] |
| Offset | `0x010` |
| Address | FIREWALL: `0x40011C10` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `FIREWALL->VDSSA` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:6] | [[FIREWALL_VDSSA.ADD|ADD]] | read-write | Volatile data segment start address |

## Related
- [[STM32L412 FIREWALL]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
