---
tags: [reference, function, hal, module-rcc]
status: stub
gen: a4d16e395c44
---
# HAL_RCCEx_CRS_ErrorCallback

**RCCEx Clock Recovery System Error interrupt callback.**

```c
void HAL_RCCEx_CRS_ErrorCallback(uint32_t Error);
```

## Parameters
- `Error`: Combination of Error status. This parameter can be a combination of the following values: RCC_CRS_SYNCERR RCC_CRS_SYNCMISS RCC_CRS_TRIMOVF

## Returns
none

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
