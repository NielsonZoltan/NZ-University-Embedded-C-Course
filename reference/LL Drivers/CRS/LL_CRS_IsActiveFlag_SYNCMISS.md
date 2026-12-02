---
tags: [reference, function, ll, module-crs]
status: stub
gen: da6ea7b728ea
---
# LL_CRS_IsActiveFlag_SYNCMISS

**Check if SYNC missed error signal occurred or not**

```c
uint32_t LL_CRS_IsActiveFlag_SYNCMISS(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[CRS_ISR.SYNCMISS]] (`ISR` `SYNCMISS`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
