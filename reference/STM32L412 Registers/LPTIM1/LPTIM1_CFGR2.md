---
tags: [reference, register, stm32l412, lptim]
status: stub
gen: 12bc7cccb35f
---
# LPTIM1_CFGR2

**configuration register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 LPTIM1|LPTIM1]] |
| Offset | `0x024` |
| Address | LPTIM1: `0x40007C24`, LPTIM2: `0x40009424` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5:4] | [[LPTIM1_CFGR2.IN2SEL|IN2SEL]] | read-write | LPTIM input 2 selection |
| [1:0] | [[LPTIM1_CFGR2.IN1SEL|IN1SEL]] | read-write | LPTIM input 1 selection |

## Related
- [[STM32L412 LPTIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
