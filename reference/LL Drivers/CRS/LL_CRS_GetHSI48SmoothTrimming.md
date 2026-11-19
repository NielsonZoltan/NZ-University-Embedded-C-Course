---
tags: [reference, function, ll, module-crs]
status: stub
gen: d80c29fcaceb
---
# LL_CRS_GetHSI48SmoothTrimming

**Get HSI48 oscillator smooth trimming**

```c
uint32_t LL_CRS_GetHSI48SmoothTrimming(void);
```

## Returns
a number between Min_Data = 0 and Max_Data = 127 for STM32L412/L422 or 63 otherwise

## Registers it touches
- [[CRS_CR.TRIM]] (`CR` `TRIM`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
