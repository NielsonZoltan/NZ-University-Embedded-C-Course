---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: d250d0d84cbd
---
# CRS_CFGR.FELIM

**Frequency error limit**

| | |
|---|---|
| Register | [[CRS_CFGR]] |
| Bits | `[23:16]` (8 bits) |
| Access | read-write |
| Reset value | `34` (`0x22`) |
| CMSIS macros | `CRS_CFGR_FELIM`, `CRS_CFGR_FELIM_Msk`, `CRS_CFGR_FELIM_Pos` |

## In C
```c
uint32_t v = (CRS->CFGR & CRS_CFGR_FELIM_Msk) >> CRS_CFGR_FELIM_Pos;  // read
CRS->CFGR = (CRS->CFGR & ~CRS_CFGR_FELIM_Msk) | (new_value << CRS_CFGR_FELIM_Pos);  // write
```

## Driver functions that use it
[[LL_CRS_GetFreqErrorLimit]], [[LL_CRS_SetFreqErrorLimit]]

## Related
- [[CRS_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
