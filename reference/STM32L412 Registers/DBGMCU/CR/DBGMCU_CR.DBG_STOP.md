---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: 684f0cace937
---
# DBGMCU_CR.DBG_STOP

**Debug Stop mode**

| | |
|---|---|
| Register | [[DBGMCU_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_CR_DBG_STOP`, `DBGMCU_CR_DBG_STOP_Msk`, `DBGMCU_CR_DBG_STOP_Pos` |

## In C
```c
DBGMCU->CR |= DBGMCU_CR_DBG_STOP;    // set
DBGMCU->CR &= ~DBGMCU_CR_DBG_STOP;   // clear
if (DBGMCU->CR & DBGMCU_CR_DBG_STOP) { }  // test
```

## Related
- [[DBGMCU_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
