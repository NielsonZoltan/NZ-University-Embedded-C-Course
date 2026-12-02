---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 59d3ff7c1210
---
# LPTIM1_CFGR.PRELOAD

**Registers update mode**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_PRELOAD`, `LPTIM_CFGR_PRELOAD_Msk`, `LPTIM_CFGR_PRELOAD_Pos` |

## In C
```c
LPTIM1->CFGR |= LPTIM_CFGR_PRELOAD;    // set
LPTIM1->CFGR &= ~LPTIM_CFGR_PRELOAD;   // clear
if (LPTIM1->CFGR & LPTIM_CFGR_PRELOAD) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_GetUpdateMode]], [[LL_LPTIM_SetUpdateMode]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
