---
tags: [reference, function, hal, module-qspi]
status: stub
gen: de60a523eee6
---
# HAL_QSPI_SetTimeout

**Set QSPI timeout.**

```c
void HAL_QSPI_SetTimeout(QSPI_HandleTypeDef *hqspi, uint32_t Timeout);
```

## Parameters
- `hqspi`: QSPI handle.
- `Timeout`: Timeout for the QSPI memory access.

## Returns
None

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
