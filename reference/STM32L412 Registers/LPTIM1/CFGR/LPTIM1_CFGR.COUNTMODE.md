---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 7094b9ea478b
---
# LPTIM1_CFGR.COUNTMODE

**counter mode enabled**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_COUNTMODE`, `LPTIM_CFGR_COUNTMODE_Msk`, `LPTIM_CFGR_COUNTMODE_Pos` |

## In C
```c
LPTIM1->CFGR |= LPTIM_CFGR_COUNTMODE;    // set
LPTIM1->CFGR &= ~LPTIM_CFGR_COUNTMODE;   // clear
if (LPTIM1->CFGR & LPTIM_CFGR_COUNTMODE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_GetCounterMode]], [[LL_LPTIM_SetCounterMode]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
