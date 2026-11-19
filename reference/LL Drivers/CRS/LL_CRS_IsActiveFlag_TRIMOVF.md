---
tags: [reference, function, ll, module-crs]
status: stub
gen: c13e45bbd710
---
# LL_CRS_IsActiveFlag_TRIMOVF

**Check if Trimming overflow or underflow occurred or not**

```c
uint32_t LL_CRS_IsActiveFlag_TRIMOVF(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[CRS_ISR.TRIMOVF]] (`ISR` `TRIMOVF`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
