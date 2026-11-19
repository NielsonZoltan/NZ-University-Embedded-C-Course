---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: d9a8a765c456
---
# CRS_CFGR.SYNCPOL

**SYNC polarity selection**

| | |
|---|---|
| Register | [[CRS_CFGR]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CFGR_SYNCPOL`, `CRS_CFGR_SYNCPOL_Msk`, `CRS_CFGR_SYNCPOL_Pos` |

## In C
```c
CRS->CFGR |= CRS_CFGR_SYNCPOL;    // set
CRS->CFGR &= ~CRS_CFGR_SYNCPOL;   // clear
if (CRS->CFGR & CRS_CFGR_SYNCPOL) { }  // test
```

## Driver functions that use it
[[LL_CRS_ConfigSynchronization]], [[LL_CRS_GetSyncPolarity]], [[LL_CRS_SetSyncPolarity]]

## Related
- [[CRS_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
