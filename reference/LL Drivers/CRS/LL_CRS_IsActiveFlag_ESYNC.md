---
tags: [reference, function, ll, module-crs]
status: stub
gen: df78159f528b
---
# LL_CRS_IsActiveFlag_ESYNC

**Check if Expected SYNC signal occurred or not**

```c
uint32_t LL_CRS_IsActiveFlag_ESYNC(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[CRS_ISR.ESYNCF]] (`ISR` `ESYNCF`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
