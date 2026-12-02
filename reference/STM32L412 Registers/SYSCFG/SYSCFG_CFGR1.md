---
tags: [reference, register, stm32l412, syscfg]
status: stub
gen: 28f300ee365a
---
# SYSCFG_CFGR1

**configuration register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 SYSCFG|SYSCFG]] |
| Offset | `0x004` |
| Address | SYSCFG: `0x40010004` |
| Reset value | `0x7C000001` |
| Access | read-write |
| In C (CMSIS) | `SYSCFG->CFGR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:26] | [[SYSCFG_CFGR1.FPU_IE|FPU_IE]] | read-write | Floating Point Unit interrupts enable bits |
| [22] | [[SYSCFG_CFGR1.I2C3_FMP|I2C3_FMP]] | read-write | I2C3 Fast-mode Plus driving capability activation |
| [21] | [[SYSCFG_CFGR1.I2C2_FMP|I2C2_FMP]] | read-write | I2C2 Fast-mode Plus driving capability activation |
| [20] | [[SYSCFG_CFGR1.I2C1_FMP|I2C1_FMP]] | read-write | I2C1 Fast-mode Plus driving capability activation |
| [19] | [[SYSCFG_CFGR1.I2C_PB9_FMP|I2C_PB9_FMP]] | read-write | Fast-mode Plus (Fm+) driving capability activation on PB9 |
| [18] | [[SYSCFG_CFGR1.I2C_PB8_FMP|I2C_PB8_FMP]] | read-write | Fast-mode Plus (Fm+) driving capability activation on PB8 |
| [17] | [[SYSCFG_CFGR1.I2C_PB7_FMP|I2C_PB7_FMP]] | read-write | Fast-mode Plus (Fm+) driving capability activation on PB7 |
| [16] | [[SYSCFG_CFGR1.I2C_PB6_FMP|I2C_PB6_FMP]] | read-write | Fast-mode Plus (Fm+) driving capability activation on PB6 |
| [8] | [[SYSCFG_CFGR1.BOOSTEN|BOOSTEN]] | read-write | I/O analog switch voltage booster enable |
| [0] | [[SYSCFG_CFGR1.FWDIS|FWDIS]] | read-write | Firewall disable |

## Related
- [[STM32L412 SYSCFG]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
