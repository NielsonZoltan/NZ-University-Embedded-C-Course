---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: 5c45d37e5ec6
---
# DBGMCU_APB1FZR1.DBG_RTC_STOP

**RTC counter stopped when core is halted**

| | |
|---|---|
| Register | [[DBGMCU_APB1FZR1]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_APB1FZR1_DBG_RTC_STOP`, `DBGMCU_APB1FZR1_DBG_RTC_STOP_Msk`, `DBGMCU_APB1FZR1_DBG_RTC_STOP_Pos` |

## In C
```c
DBGMCU->APB1FZR1 |= DBGMCU_APB1FZR1_DBG_RTC_STOP;    // set
DBGMCU->APB1FZR1 &= ~DBGMCU_APB1FZR1_DBG_RTC_STOP;   // clear
if (DBGMCU->APB1FZR1 & DBGMCU_APB1FZR1_DBG_RTC_STOP) { }  // test
```

## Related
- [[DBGMCU_APB1FZR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
