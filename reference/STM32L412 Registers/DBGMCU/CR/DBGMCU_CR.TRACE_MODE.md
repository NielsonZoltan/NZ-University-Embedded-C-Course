---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: 511b0de91db9
---
# DBGMCU_CR.TRACE_MODE

**Trace pin assignment control**

| | |
|---|---|
| Register | [[DBGMCU_CR]] |
| Bits | `[7:6]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_CR_TRACE_MODE`, `DBGMCU_CR_TRACE_MODE_Msk`, `DBGMCU_CR_TRACE_MODE_Pos` |

## In C
```c
uint32_t v = (DBGMCU->CR & DBGMCU_CR_TRACE_MODE_Msk) >> DBGMCU_CR_TRACE_MODE_Pos;  // read
DBGMCU->CR = (DBGMCU->CR & ~DBGMCU_CR_TRACE_MODE_Msk) | (new_value << DBGMCU_CR_TRACE_MODE_Pos);  // write
```

## Related
- [[DBGMCU_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
