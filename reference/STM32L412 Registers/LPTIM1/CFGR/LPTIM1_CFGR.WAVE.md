---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 5ff6c3389a7b
---
# LPTIM1_CFGR.WAVE

**Waveform shape**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[20]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_WAVE`, `LPTIM_CFGR_WAVE_Msk`, `LPTIM_CFGR_WAVE_Pos` |

## In C
```c
LPTIM1->CFGR |= LPTIM_CFGR_WAVE;    // set
LPTIM1->CFGR &= ~LPTIM_CFGR_WAVE;   // clear
if (LPTIM1->CFGR & LPTIM_CFGR_WAVE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_GetWaveform]], [[LL_LPTIM_SetWaveform]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
