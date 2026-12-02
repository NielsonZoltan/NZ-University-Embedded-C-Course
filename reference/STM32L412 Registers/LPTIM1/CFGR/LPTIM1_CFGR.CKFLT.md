---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 11f809f5db5d
---
# LPTIM1_CFGR.CKFLT

**Configurable digital filter for external clock**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[4:3]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_CKFLT`, `LPTIM_CFGR_CKFLT_Msk`, `LPTIM_CFGR_CKFLT_Pos` |

## In C
```c
uint32_t v = (LPTIM1->CFGR & LPTIM_CFGR_CKFLT_Msk) >> LPTIM_CFGR_CKFLT_Pos;  // read
LPTIM1->CFGR = (LPTIM1->CFGR & ~LPTIM_CFGR_CKFLT_Msk) | (new_value << LPTIM_CFGR_CKFLT_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_GetClockFilter]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
