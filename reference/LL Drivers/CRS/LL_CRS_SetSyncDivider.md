---
tags: [reference, function, ll, module-crs]
status: stub
gen: 9b4353c771d3
---
# LL_CRS_SetSyncDivider

**Set division factor for SYNC signal**

```c
void LL_CRS_SetSyncDivider(uint32_t Divider);
```

## Parameters
- `Divider`: This parameter can be one of the following values: LL_CRS_SYNC_DIV_1 LL_CRS_SYNC_DIV_2 LL_CRS_SYNC_DIV_4 LL_CRS_SYNC_DIV_8 LL_CRS_SYNC_DIV_16 LL_CRS_SYNC_DIV_32 LL_CRS_SYNC_DIV_64 LL_CRS_SYNC_DIV_128

## Returns
None

## Registers it touches
- [[CRS_CFGR.SYNCDIV]] (`CFGR` `SYNCDIV`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
