---
tags: [reference, function, ll, module-crs]
status: stub
gen: 9a2dabd0b3a2
---
# LL_CRS_ClearFlag_ERR

**Clear TRIMOVF, SYNCMISS and SYNCERR bits and consequently also the ERR flag**

```c
void LL_CRS_ClearFlag_ERR(void);
```

## Returns
None

## Registers it touches
- [[CRS_ICR.ERRC]] (`ICR` `ERRC`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
