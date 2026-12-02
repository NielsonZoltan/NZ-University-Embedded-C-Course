---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 74084b50a679
---
# HAL_QSPI_Abort_IT

**Abort the current transmission (non-blocking function)**

```c
HAL_StatusTypeDef HAL_QSPI_Abort_IT(QSPI_HandleTypeDef *hqspi);
```

## Parameters
- `hqspi`: QSPI handle

## Returns
HAL status

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
