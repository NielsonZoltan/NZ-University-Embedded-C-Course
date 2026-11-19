---
tags: [reference, function, ll, module-crs]
status: stub
gen: cbee8dc02c61
---
# LL_CRS_IsEnabledAutoTrimming

**Check if Automatic trimming is enabled or not**

```c
uint32_t LL_CRS_IsEnabledAutoTrimming(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[CRS_CR.AUTOTRIMEN]] (`CR` `AUTOTRIMEN`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
