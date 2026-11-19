---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 4ce97323ab25
---
# CRS_CFGR.RELOAD

**Counter reload value**

| | |
|---|---|
| Register | [[CRS_CFGR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `47999` (`0xBB7F`) |
| CMSIS macros | `CRS_CFGR_RELOAD`, `CRS_CFGR_RELOAD_Msk`, `CRS_CFGR_RELOAD_Pos` |

## In C
```c
uint32_t v = (CRS->CFGR & CRS_CFGR_RELOAD_Msk) >> CRS_CFGR_RELOAD_Pos;  // read
CRS->CFGR = (CRS->CFGR & ~CRS_CFGR_RELOAD_Msk) | (new_value << CRS_CFGR_RELOAD_Pos);  // write
```

## Driver functions that use it
[[LL_CRS_GetReloadCounter]], [[LL_CRS_SetReloadCounter]]

## Related
- [[CRS_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
