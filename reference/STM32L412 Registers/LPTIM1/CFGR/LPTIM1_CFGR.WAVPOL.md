---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 8ff65da5765c
---
# LPTIM1_CFGR.WAVPOL

**Waveform shape polarity**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[21]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_WAVPOL`, `LPTIM_CFGR_WAVPOL_Msk`, `LPTIM_CFGR_WAVPOL_Pos` |

## In C
```c
LPTIM1->CFGR |= LPTIM_CFGR_WAVPOL;    // set
LPTIM1->CFGR &= ~LPTIM_CFGR_WAVPOL;   // clear
if (LPTIM1->CFGR & LPTIM_CFGR_WAVPOL) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_ConfigOutput]], [[LL_LPTIM_GetPolarity]], [[LL_LPTIM_SetPolarity]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
