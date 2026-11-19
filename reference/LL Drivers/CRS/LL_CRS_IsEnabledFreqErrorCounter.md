---
tags: [reference, function, ll, module-crs]
status: stub
gen: 7619b7dc910c
---
# LL_CRS_IsEnabledFreqErrorCounter

**Check if Frequency error counter is enabled or not**

```c
uint32_t LL_CRS_IsEnabledFreqErrorCounter(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[CRS_CR.CEN]] (`CR` `CEN`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
