---
tags: [reference, function, hal, module-spi]
status: stub
gen: 82153f98db81
---
# HAL_SPI_RxHalfCpltCallback

**Rx Half Transfer completed callback.**

```c
void HAL_SPI_RxHalfCpltCallback(SPI_HandleTypeDef *hspi);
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
