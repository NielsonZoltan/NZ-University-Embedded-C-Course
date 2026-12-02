---
tags: [reference, function, ll, module-crs]
status: stub
gen: c3f244f2b6d5
---
# LL_CRS_SetSyncPolarity

**Set input polarity for the SYNC signal source**

```c
void LL_CRS_SetSyncPolarity(uint32_t Polarity);
```

## Parameters
- `Polarity`: This parameter can be one of the following values: LL_CRS_SYNC_POLARITY_RISING LL_CRS_SYNC_POLARITY_FALLING

## Returns
None

## Registers it touches
- [[CRS_CFGR.SYNCPOL]] (`CFGR` `SYNCPOL`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
