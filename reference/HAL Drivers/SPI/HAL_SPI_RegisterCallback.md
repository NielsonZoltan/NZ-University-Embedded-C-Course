---
tags: [reference, function, hal, module-spi]
status: stub
gen: a0ce48e7d684
---
# HAL_SPI_RegisterCallback

**Register a User SPI Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_SPI_RegisterCallback(SPI_HandleTypeDef *hspi, HAL_SPI_CallbackIDTypeDef CallbackID, pSPI_CallbackTypeDef pCallback);
```

## Parameters
- `hspi`: Pointer to a SPI_HandleTypeDef structure that contains the configuration information for the specified SPI.
- `CallbackID`: ID of the callback to be registered
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
