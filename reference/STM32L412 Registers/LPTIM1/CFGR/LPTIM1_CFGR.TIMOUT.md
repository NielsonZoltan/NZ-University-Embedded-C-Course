---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 79c7610333bb
---
# LPTIM1_CFGR.TIMOUT

**Timeout enable**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[19]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_TIMOUT`, `LPTIM_CFGR_TIMOUT_Msk`, `LPTIM_CFGR_TIMOUT_Pos` |

## In C
```c
LPTIM1->CFGR |= LPTIM_CFGR_TIMOUT;    // set
LPTIM1->CFGR &= ~LPTIM_CFGR_TIMOUT;   // clear
if (LPTIM1->CFGR & LPTIM_CFGR_TIMOUT) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableTimeout]], [[LL_LPTIM_EnableTimeout]], [[LL_LPTIM_IsEnabledTimeout]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
