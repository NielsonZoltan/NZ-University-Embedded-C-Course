---
tags: [reference, register, stm32l412, crs]
status: stub
gen: 5702522c4625
---
# CRS_CFGR

**configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 CRS|CRS]] |
| Offset | `0x004` |
| Address | CRS: `0x40006004` |
| Reset value | `0x2022BB7F` |
| Access | read-write |
| In C (CMSIS) | `CRS->CFGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[CRS_CFGR.SYNCPOL|SYNCPOL]] | read-write | SYNC polarity selection |
| [29:28] | [[CRS_CFGR.SYNCSRC|SYNCSRC]] | read-write | SYNC signal source selection |
| [26:24] | [[CRS_CFGR.SYNCDIV|SYNCDIV]] | read-write | SYNC divider |
| [23:16] | [[CRS_CFGR.FELIM|FELIM]] | read-write | Frequency error limit |
| [15:0] | [[CRS_CFGR.RELOAD|RELOAD]] | read-write | Counter reload value |

## Driver functions that use it
[[LL_CRS_ConfigSynchronization]], [[LL_CRS_GetFreqErrorLimit]], [[LL_CRS_GetReloadCounter]], [[LL_CRS_GetSyncDivider]], [[LL_CRS_GetSyncPolarity]], [[LL_CRS_GetSyncSignalSource]], [[LL_CRS_SetFreqErrorLimit]], [[LL_CRS_SetReloadCounter]], [[LL_CRS_SetSyncDivider]], [[LL_CRS_SetSyncPolarity]], [[LL_CRS_SetSyncSignalSource]]

## Related
- [[STM32L412 CRS]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
