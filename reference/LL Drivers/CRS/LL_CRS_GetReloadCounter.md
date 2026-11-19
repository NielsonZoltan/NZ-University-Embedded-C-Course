---
tags: [reference, function, ll, module-crs]
status: stub
gen: 238a7511489b
---
# LL_CRS_GetReloadCounter

**Get counter reload value**

```c
uint32_t LL_CRS_GetReloadCounter(void);
```

## Returns
a number between Min_Data = 0 and Max_Data = 0xFFFF

## Registers it touches
- [[CRS_CFGR.RELOAD]] (`CFGR` `RELOAD`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
