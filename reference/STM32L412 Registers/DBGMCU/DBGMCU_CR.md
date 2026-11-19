---
tags: [reference, register, stm32l412, dbgmcu]
status: stub
gen: 7aa1d04e9551
---
# DBGMCU_CR

**Debug MCU configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 DBGMCU|DBGMCU]] |
| Offset | `0x004` |
| Address | DBGMCU: `0xE0042004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `DBGMCU->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:6] | [[DBGMCU_CR.TRACE_MODE|TRACE_MODE]] | read-write | Trace pin assignment control |
| [5] | [[DBGMCU_CR.TRACE_IOEN|TRACE_IOEN]] | read-write | Trace pin assignment control |
| [2] | [[DBGMCU_CR.DBG_STANDBY|DBG_STANDBY]] | read-write | Debug Standby mode |
| [1] | [[DBGMCU_CR.DBG_STOP|DBG_STOP]] | read-write | Debug Stop mode |
| [0] | [[DBGMCU_CR.DBG_SLEEP|DBG_SLEEP]] | read-write | Debug Sleep mode |

## Related
- [[STM32L412 DBGMCU]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
