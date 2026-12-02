---
tags: [reference, function, ll, module-crs]
status: stub
gen: 680380c0b9a5
---
# LL_CRS_GetFreqErrorDirection

**Get the frequency error direction latched in the time of the last SYNC event**

```c
uint32_t LL_CRS_GetFreqErrorDirection(void);
```

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[CRS_ISR.FEDIR]] (`ISR` `FEDIR`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
