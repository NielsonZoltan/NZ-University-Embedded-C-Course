---
tags: [reference, function, ll, module-crs]
status: stub
gen: f44ba3d531c6
---
# LL_CRS_SetSyncSignalSource

**Set SYNC signal source**

```c
void LL_CRS_SetSyncSignalSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_CRS_SYNC_SOURCE_GPIO LL_CRS_SYNC_SOURCE_LSE LL_CRS_SYNC_SOURCE_USB

## Returns
None

## Registers it touches
- [[CRS_CFGR.SYNCSRC]] (`CFGR` `SYNCSRC`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
