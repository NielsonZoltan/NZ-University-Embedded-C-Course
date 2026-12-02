---
tags: [reference, function, hal, module-spi]
status: stub
gen: e717dcbb9ae9
---
# HAL_SPI_UnRegisterCallback

**Unregister an SPI Callback SPI callback is redirected to the weak predefined callback**

```c
HAL_StatusTypeDef HAL_SPI_UnRegisterCallback(SPI_HandleTypeDef *hspi, HAL_SPI_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hspi`: Pointer to a SPI_HandleTypeDef structure that contains the configuration information for the specified SPI.
- `CallbackID`: ID of the callback to be unregistered

## Returns
HAL status

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
