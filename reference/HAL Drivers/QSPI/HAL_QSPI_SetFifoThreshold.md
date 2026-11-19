---
tags: [reference, function, hal, module-qspi]
status: stub
gen: da21ca8fd6ba
---
# HAL_QSPI_SetFifoThreshold

**Set QSPI Fifo threshold.**

```c
HAL_StatusTypeDef HAL_QSPI_SetFifoThreshold(QSPI_HandleTypeDef *hqspi, uint32_t Threshold);
```

## Parameters
- `hqspi`: QSPI handle.
- `Threshold`: Threshold of the Fifo (value between 1 and 16).

## Returns
HAL status

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
