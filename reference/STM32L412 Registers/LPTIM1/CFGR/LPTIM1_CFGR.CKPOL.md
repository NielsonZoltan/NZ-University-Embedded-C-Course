---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 347f71acddba
---
# LPTIM1_CFGR.CKPOL

**Clock Polarity**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[2:1]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_CKPOL`, `LPTIM_CFGR_CKPOL_Msk`, `LPTIM_CFGR_CKPOL_Pos` |

## In C
```c
uint32_t v = (LPTIM1->CFGR & LPTIM_CFGR_CKPOL_Msk) >> LPTIM_CFGR_CKPOL_Pos;  // read
LPTIM1->CFGR = (LPTIM1->CFGR & ~LPTIM_CFGR_CKPOL_Msk) | (new_value << LPTIM_CFGR_CKPOL_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_ConfigClock]], [[LL_LPTIM_GetClockPolarity]], [[LL_LPTIM_GetEncoderMode]], [[LL_LPTIM_SetEncoderMode]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
