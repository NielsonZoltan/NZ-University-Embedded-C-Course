---
tags: [reference, register, stm32l412, firewall]
status: stub
gen: cc4cc9215d38
---
# FIREWALL_NVDSSA

**Non-volatile data segment start address**

| | |
|---|---|
| Peripheral | [[STM32L412 FIREWALL|FIREWALL]] |
| Offset | `0x008` |
| Address | FIREWALL: `0x40011C08` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `FIREWALL->NVDSSA` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23:8] | [[FIREWALL_NVDSSA.ADD|ADD]] | read-write | Non-volatile data segment start address |

## Related
- [[STM32L412 FIREWALL]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
