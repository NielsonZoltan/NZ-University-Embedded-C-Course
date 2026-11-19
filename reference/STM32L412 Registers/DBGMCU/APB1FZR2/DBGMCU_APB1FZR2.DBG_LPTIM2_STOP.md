---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: abd5b0148c14
---
# DBGMCU_APB1FZR2.DBG_LPTIM2_STOP

**LPTIM2 counter stopped when core is halted**

| | |
|---|---|
| Register | [[DBGMCU_APB1FZR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_APB1FZR2_DBG_LPTIM2_STOP`, `DBGMCU_APB1FZR2_DBG_LPTIM2_STOP_Msk`, `DBGMCU_APB1FZR2_DBG_LPTIM2_STOP_Pos` |

## In C
```c
DBGMCU->APB1FZR2 |= DBGMCU_APB1FZR2_DBG_LPTIM2_STOP;    // set
DBGMCU->APB1FZR2 &= ~DBGMCU_APB1FZR2_DBG_LPTIM2_STOP;   // clear
if (DBGMCU->APB1FZR2 & DBGMCU_APB1FZR2_DBG_LPTIM2_STOP) { }  // test
```

## Related
- [[DBGMCU_APB1FZR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
