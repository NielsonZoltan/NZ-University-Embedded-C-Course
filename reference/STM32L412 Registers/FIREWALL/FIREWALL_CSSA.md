---
tags: [reference, register, stm32l412, firewall]
status: stub
gen: 073638cea6e2
---
# FIREWALL_CSSA

**Code segment start address**

| | |
|---|---|
| Peripheral | [[STM32L412 FIREWALL|FIREWALL]] |
| Offset | `0x000` |
| Address | FIREWALL: `0x40011C00` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `FIREWALL->CSSA` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23:8] | [[FIREWALL_CSSA.ADD|ADD]] | read-write | code segment start address |

## Related
- [[STM32L412 FIREWALL]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
