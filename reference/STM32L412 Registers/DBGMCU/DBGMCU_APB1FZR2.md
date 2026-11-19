---
tags: [reference, register, stm32l412, dbgmcu]
status: stub
gen: 61d4b26c5cd7
---
# DBGMCU_APB1FZR2

**Debug MCU APB1 freeze register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 DBGMCU|DBGMCU]] |
| Offset | `0x00C` |
| Address | DBGMCU: `0xE004200C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `DBGMCU->APB1FZR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5] | [[DBGMCU_APB1FZR2.DBG_LPTIM2_STOP|DBG_LPTIM2_STOP]] | read-write | LPTIM2 counter stopped when core is halted |

## Related
- [[STM32L412 DBGMCU]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
