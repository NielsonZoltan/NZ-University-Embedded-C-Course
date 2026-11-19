---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: af80b2ae5288
---
# CRS_CFGR.SYNCSRC

**SYNC signal source selection**

| | |
|---|---|
| Register | [[CRS_CFGR]] |
| Bits | `[29:28]` (2 bits) |
| Access | read-write |
| Reset value | `2` (`0x2`) |
| CMSIS macros | `CRS_CFGR_SYNCSRC`, `CRS_CFGR_SYNCSRC_Msk`, `CRS_CFGR_SYNCSRC_Pos` |

## In C
```c
uint32_t v = (CRS->CFGR & CRS_CFGR_SYNCSRC_Msk) >> CRS_CFGR_SYNCSRC_Pos;  // read
CRS->CFGR = (CRS->CFGR & ~CRS_CFGR_SYNCSRC_Msk) | (new_value << CRS_CFGR_SYNCSRC_Pos);  // write
```

## Driver functions that use it
[[LL_CRS_GetSyncSignalSource]], [[LL_CRS_SetSyncSignalSource]]

## Related
- [[CRS_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
