---
tags: [reference, function, hal, module-spi]
status: stub
gen: 1f50c3386398
---
# HAL_SPI_GetError

**Return the SPI error code.**

```c
uint32_t HAL_SPI_GetError(const SPI_HandleTypeDef *hspi);
```

## Parameters
- `hspi`: pointer to a SPI_HandleTypeDef structure that contains the configuration information for SPI module.

## Returns
SPI error code in bitmap format

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
