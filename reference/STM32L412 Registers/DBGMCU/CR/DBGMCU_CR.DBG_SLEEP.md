---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: ff3c9ccf17d3
---
# DBGMCU_CR.DBG_SLEEP

**Debug Sleep mode**

| | |
|---|---|
| Register | [[DBGMCU_CR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_CR_DBG_SLEEP`, `DBGMCU_CR_DBG_SLEEP_Msk`, `DBGMCU_CR_DBG_SLEEP_Pos` |

## In C
```c
DBGMCU->CR |= DBGMCU_CR_DBG_SLEEP;    // set
DBGMCU->CR &= ~DBGMCU_CR_DBG_SLEEP;   // clear
if (DBGMCU->CR & DBGMCU_CR_DBG_SLEEP) { }  // test
```

## Related
- [[DBGMCU_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
