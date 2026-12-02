---
tags: [reference, function, ll, module-crs]
status: stub
gen: 4162cc2a1c32
---
# LL_CRS_GetFreqErrorLimit

**Get frequency error limit**

```c
uint32_t LL_CRS_GetFreqErrorLimit(void);
```

## Returns
A number between Min_Data = 0 and Max_Data = 255

## Registers it touches
- [[CRS_CFGR.FELIM]] (`CFGR` `FELIM`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
