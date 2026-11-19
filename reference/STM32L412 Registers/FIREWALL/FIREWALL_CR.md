---
tags: [reference, register, stm32l412, firewall]
status: stub
gen: ebfecfdf4e84
---
# FIREWALL_CR

**Configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 FIREWALL|FIREWALL]] |
| Offset | `0x020` |
| Address | FIREWALL: `0x40011C20` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `FIREWALL->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [2] | [[FIREWALL_CR.VDE|VDE]] | read-write | Volatile data execution |
| [1] | [[FIREWALL_CR.VDS|VDS]] | read-write | Volatile data shared |
| [0] | [[FIREWALL_CR.FPA|FPA]] | read-write | Firewall pre alarm |

## Related
- [[STM32L412 FIREWALL]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
