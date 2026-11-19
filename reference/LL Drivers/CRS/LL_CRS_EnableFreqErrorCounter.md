---
tags: [reference, function, ll, module-crs]
status: stub
gen: f5e8cc8a9fd5
---
# LL_CRS_EnableFreqErrorCounter

**Enable Frequency error counter**

```c
void LL_CRS_EnableFreqErrorCounter(void);
```

## Returns
None

## Notes from ST
- When this bit is set, the CRS_CFGR register is write-protected and cannot be modified

## Registers it touches
- [[CRS_CR.CEN]] (`CR` `CEN`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
