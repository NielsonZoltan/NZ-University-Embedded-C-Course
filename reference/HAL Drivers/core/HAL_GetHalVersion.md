---
tags: [reference, function, hal, module-core]
status: stub
gen: 1a802854198f
---
# HAL_GetHalVersion

**Return the HAL revision.**

```c
uint32_t HAL_GetHalVersion(void);
```

## Returns
version : 0xXYZR (8bits for each decimal, R for RC)

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
