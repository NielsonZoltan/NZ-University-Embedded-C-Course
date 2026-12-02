---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: fd38aefe0b70
---
# DBGMCU_CR.TRACE_IOEN

**Trace pin assignment control**

| | |
|---|---|
| Register | [[DBGMCU_CR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_CR_TRACE_IOEN`, `DBGMCU_CR_TRACE_IOEN_Msk`, `DBGMCU_CR_TRACE_IOEN_Pos` |

## In C
```c
DBGMCU->CR |= DBGMCU_CR_TRACE_IOEN;    // set
DBGMCU->CR &= ~DBGMCU_CR_TRACE_IOEN;   // clear
if (DBGMCU->CR & DBGMCU_CR_TRACE_IOEN) { }  // test
```

## Related
- [[DBGMCU_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
