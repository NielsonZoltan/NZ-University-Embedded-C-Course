---
tags: [reference, function, hal, module-spi]
status: stub
gen: 190b28f9ba8d
---
# HAL_SPI_DeInit

**De-Initialize the SPI peripheral.**

```c
HAL_StatusTypeDef HAL_SPI_DeInit(SPI_HandleTypeDef *hspi);
```

## Parameters
- `hspi`: pointer to a SPI_HandleTypeDef structure that contains the configuration information for SPI module.

## Returns
HAL status

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
