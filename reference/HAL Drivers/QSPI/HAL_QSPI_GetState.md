---
tags: [reference, function, hal, module-qspi]
status: stub
gen: c1291b37b0d6
---
# HAL_QSPI_GetState

**Return the QSPI handle state.**

```c
HAL_QSPI_StateTypeDef HAL_QSPI_GetState(const QSPI_HandleTypeDef *hqspi);
```

## Parameters
- `hqspi`: QSPI handle

## Returns
HAL state

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
