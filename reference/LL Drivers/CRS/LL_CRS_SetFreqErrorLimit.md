---
tags: [reference, function, ll, module-crs]
status: stub
gen: ee076ddfb978
---
# LL_CRS_SetFreqErrorLimit

**Set frequency error limit**

```c
void LL_CRS_SetFreqErrorLimit(uint32_t Value);
```

## Parameters
- `Value`: a number between Min_Data = 0 and Max_Data = 255

## Returns
None

## Notes from ST
- Default value can be set thanks to @ref LL_CRS_ERRORLIMIT_DEFAULT

## Registers it touches
- [[CRS_CFGR.FELIM]] (`CFGR` `FELIM`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
