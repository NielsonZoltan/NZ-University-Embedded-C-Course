---
tags: [reference, function, ll, module-crs]
status: stub
gen: d4f2250f26e1
---
# LL_CRS_IsEnabledIT_SYNCWARN

**Check if SYNC warning interrupt is enabled or not**

```c
uint32_t LL_CRS_IsEnabledIT_SYNCWARN(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[CRS_CR.SYNCWARNIE]] (`CR` `SYNCWARNIE`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
