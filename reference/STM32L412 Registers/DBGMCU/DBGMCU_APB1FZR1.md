---
tags: [reference, register, stm32l412, dbgmcu]
status: stub
gen: dd3352b88968
---
# DBGMCU_APB1FZR1

**Debug MCU APB1 freeze register1**

| | |
|---|---|
| Peripheral | [[STM32L412 DBGMCU|DBGMCU]] |
| Offset | `0x008` |
| Address | DBGMCU: `0xE0042008` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `DBGMCU->APB1FZR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[DBGMCU_APB1FZR1.DBG_LPTIM1_STOP|DBG_LPTIM1_STOP]] | read-write | LPTIM1 counter stopped when core is halted |
| [25] | [[DBGMCU_APB1FZR1.DBG_CAN_STOP|DBG_CAN_STOP]] | read-write | bxCAN stopped when core is halted |
| [23] | [[DBGMCU_APB1FZR1.DBG_I2C3_STOP|DBG_I2C3_STOP]] | read-write | I2C3 SMBUS timeout counter stopped when core is halted |
| [22] | [[DBGMCU_APB1FZR1.DBG_I2C2_STOP|DBG_I2C2_STOP]] | read-write | I2C2 SMBUS timeout counter stopped when core is halted |
| [21] | [[DBGMCU_APB1FZR1.DBG_I2C1_STOP|DBG_I2C1_STOP]] | read-write | I2C1 SMBUS timeout counter stopped when core is halted |
| [12] | [[DBGMCU_APB1FZR1.DBG_IWDG_STOP|DBG_IWDG_STOP]] | read-write | Independent watchdog counter stopped when core is halted |
| [11] | [[DBGMCU_APB1FZR1.DBG_WWDG_STOP|DBG_WWDG_STOP]] | read-write | Window watchdog counter stopped when core is halted |
| [10] | [[DBGMCU_APB1FZR1.DBG_RTC_STOP|DBG_RTC_STOP]] | read-write | RTC counter stopped when core is halted |
| [5] | [[DBGMCU_APB1FZR1.DBG_TIM7_STOP|DBG_TIM7_STOP]] | read-write | TIM7 counter stopped when core is halted |
| [4] | [[DBGMCU_APB1FZR1.DBG_TIM6_STOP|DBG_TIM6_STOP]] | read-write | TIM6 counter stopped when core is halted |
| [0] | [[DBGMCU_APB1FZR1.DBG_TIM2_STOP|DBG_TIM2_STOP]] | read-write | TIM2 counter stopped when core is halted |

## Related
- [[STM32L412 DBGMCU]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
