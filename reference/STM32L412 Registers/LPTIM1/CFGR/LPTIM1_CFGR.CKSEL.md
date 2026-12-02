---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 0393bc37f8f5
---
# LPTIM1_CFGR.CKSEL

**Clock selector**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_CKSEL`, `LPTIM_CFGR_CKSEL_Msk`, `LPTIM_CFGR_CKSEL_Pos` |

## In C
```c
LPTIM1->CFGR |= LPTIM_CFGR_CKSEL;    // set
LPTIM1->CFGR &= ~LPTIM_CFGR_CKSEL;   // clear
if (LPTIM1->CFGR & LPTIM_CFGR_CKSEL) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_GetClockSource]], [[LL_LPTIM_SetClockSource]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
