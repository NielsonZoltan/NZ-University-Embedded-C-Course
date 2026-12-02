---
tags: [reference, function, ll, module-crs]
status: stub
gen: bc445118ce36
---
# LL_CRS_IsEnabledIT_SYNCOK

**Check if SYNC event OK interrupt is enabled or not**

```c
uint32_t LL_CRS_IsEnabledIT_SYNCOK(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[CRS_CR.SYNCOKIE]] (`CR` `SYNCOKIE`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
