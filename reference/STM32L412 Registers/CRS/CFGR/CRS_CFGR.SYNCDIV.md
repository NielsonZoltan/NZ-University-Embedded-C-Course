---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 6f32fda12831
---
# CRS_CFGR.SYNCDIV

**SYNC divider**

| | |
|---|---|
| Register | [[CRS_CFGR]] |
| Bits | `[26:24]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CFGR_SYNCDIV`, `CRS_CFGR_SYNCDIV_Msk`, `CRS_CFGR_SYNCDIV_Pos` |

## In C
```c
uint32_t v = (CRS->CFGR & CRS_CFGR_SYNCDIV_Msk) >> CRS_CFGR_SYNCDIV_Pos;  // read
CRS->CFGR = (CRS->CFGR & ~CRS_CFGR_SYNCDIV_Msk) | (new_value << CRS_CFGR_SYNCDIV_Pos);  // write
```

## Driver functions that use it
[[LL_CRS_GetSyncDivider]], [[LL_CRS_SetSyncDivider]]

## Related
- [[CRS_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
