---
tags: [reference, function, ll, module-crs]
status: stub
gen: 6000d27578e8
---
# LL_CRS_SetReloadCounter

**Set counter reload value**

```c
void LL_CRS_SetReloadCounter(uint32_t Value);
```

## Parameters
- `Value`: a number between Min_Data = 0 and Max_Data = 0xFFFF

## Returns
None

## Notes from ST
- Default value can be set thanks to @ref LL_CRS_RELOADVALUE_DEFAULT Otherwise it can be calculated in using macro @ref __LL_CRS_CALC_CALCULATE_RELOADVALUE (_FTARGET_, _FSYNC_)

## Registers it touches
- [[CRS_CFGR.RELOAD]] (`CFGR` `RELOAD`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
