---
tags: [reference, register, stm32l412, dbgmcu]
status: stub
gen: 5c49820df1e8
---
# DBGMCU_APB2FZR

**Debug MCU APB2 freeze register**

| | |
|---|---|
| Peripheral | [[STM32L412 DBGMCU|DBGMCU]] |
| Offset | `0x010` |
| Address | DBGMCU: `0xE0042010` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [17] | [[DBGMCU_APB2FZR.DBG_TIM16_STOP|DBG_TIM16_STOP]] | read-write | TIM16 counter stopped when core is halted |
| [16] | [[DBGMCU_APB2FZR.DBG_TIM15_STOP|DBG_TIM15_STOP]] | read-write | TIM15 counter stopped when core is halted |
| [11] | [[DBGMCU_APB2FZR.DBG_TIM1_STOP|DBG_TIM1_STOP]] | read-write | TIM1 counter stopped when core is halted |

## Related
- [[STM32L412 DBGMCU]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
