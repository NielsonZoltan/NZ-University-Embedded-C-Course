---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: 9c75d147c92a
---
# DBGMCU_APB1FZR1.DBG_IWDG_STOP

**Independent watchdog counter stopped when core is halted**

| | |
|---|---|
| Register | [[DBGMCU_APB1FZR1]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_APB1FZR1_DBG_IWDG_STOP`, `DBGMCU_APB1FZR1_DBG_IWDG_STOP_Msk`, `DBGMCU_APB1FZR1_DBG_IWDG_STOP_Pos` |

## In C
```c
DBGMCU->APB1FZR1 |= DBGMCU_APB1FZR1_DBG_IWDG_STOP;    // set
DBGMCU->APB1FZR1 &= ~DBGMCU_APB1FZR1_DBG_IWDG_STOP;   // clear
if (DBGMCU->APB1FZR1 & DBGMCU_APB1FZR1_DBG_IWDG_STOP) { }  // test
```

## Related
- [[DBGMCU_APB1FZR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
