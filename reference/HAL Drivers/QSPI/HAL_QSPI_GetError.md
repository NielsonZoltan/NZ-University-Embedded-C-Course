---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 660ab2083bcc
---
# HAL_QSPI_GetError

**Return the QSPI error code.**

```c
uint32_t HAL_QSPI_GetError(const QSPI_HandleTypeDef *hqspi);
```

## Parameters
- `hqspi`: QSPI handle

## Returns
QSPI Error Code

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
