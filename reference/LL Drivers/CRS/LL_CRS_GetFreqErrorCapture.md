---
tags: [reference, function, ll, module-crs]
status: stub
gen: e63e36ce55ad
---
# LL_CRS_GetFreqErrorCapture

**Get the frequency error counter value latched in the time of the last SYNC event**

```c
uint32_t LL_CRS_GetFreqErrorCapture(void);
```

## Returns
A number between Min_Data = 0x0000 and Max_Data = 0xFFFF

## Registers it touches
- [[CRS_ISR.FECAP]] (`ISR` `FECAP`)

## Related
- [[LL CRS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crs.h`
