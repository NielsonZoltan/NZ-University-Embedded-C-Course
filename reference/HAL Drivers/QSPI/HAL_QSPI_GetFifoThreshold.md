---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 78967927e7ee
---
# HAL_QSPI_GetFifoThreshold

**Get QSPI Fifo threshold.**

```c
uint32_t HAL_QSPI_GetFifoThreshold(const QSPI_HandleTypeDef *hqspi);
```

## Parameters
- `hqspi`: QSPI handle.

## Returns
Fifo threshold (value between 1 and 16)

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
