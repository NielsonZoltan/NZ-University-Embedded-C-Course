---
tags: [reference, function, hal, module-spi]
status: stub
gen: 6d9df5801101
---
# HAL_SPI_TxRxHalfCpltCallback

**Tx and Rx Half Transfer callback.**

```c
void HAL_SPI_TxRxHalfCpltCallback(SPI_HandleTypeDef *hspi);
```

## Parameters
- `hspi`: pointer to a SPI_HandleTypeDef structure that contains the configuration information for SPI module.

## Returns
None

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
