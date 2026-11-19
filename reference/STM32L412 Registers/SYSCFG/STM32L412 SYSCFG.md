---
tags: [reference, peripheral, stm32l412, syscfg]
status: stub
gen: e2f5a4d72db8
---
# STM32L412 SYSCFG

**System configuration controller** (SYSCFG)

| | |
|---|---|
| Base address | `0x40010000` |
| Group | SYSCFG |
| In C (CMSIS) | `SYSCFG->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[SYSCFG_MEMRMP|MEMRMP]] | memory remap register | `0x00000000` |
| `+0x004` | [[SYSCFG_CFGR1|CFGR1]] | configuration register 1 | `0x7C000001` |
| `+0x008` | [[SYSCFG_EXTICR1|EXTICR1]] | external interrupt configuration register 1 | `0x00000000` |
| `+0x00C` | [[SYSCFG_EXTICR2|EXTICR2]] | external interrupt configuration register 2 | `0x00000000` |
| `+0x010` | [[SYSCFG_EXTICR3|EXTICR3]] | external interrupt configuration register 3 | `0x00000000` |
| `+0x014` | [[SYSCFG_EXTICR4|EXTICR4]] | external interrupt configuration register 4 | `0x00000000` |
| `+0x018` | [[SYSCFG_SCSR|SCSR]] | SCSR | `0x00000000` |
| `+0x01C` | [[SYSCFG_CFGR2|CFGR2]] | CFGR2 | `0x00000000` |
| `+0x020` | [[SYSCFG_SWPR|SWPR]] | SWPR | `0x00000000` |
| `+0x024` | [[SYSCFG_SKR|SKR]] | SKR | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[System Configuration Controller]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
