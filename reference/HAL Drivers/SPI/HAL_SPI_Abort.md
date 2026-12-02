---
tags: [reference, function, hal, module-spi]
status: stub
gen: ea16084af3b9
---
# HAL_SPI_Abort

**Abort ongoing transfer (blocking mode).**

```c
HAL_StatusTypeDef HAL_SPI_Abort(SPI_HandleTypeDef *hspi);
```

## Parameters
- `hspi`: SPI handle.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing transfer (Tx and Rx), started in Interrupt or DMA mode. This procedure performs following operations : - Disable SPI Interrupts (depending of transfer direction) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort (in case of transfer in DMA mode) - Set handle State to READY
- This procedure is executed in blocking mode : when exiting function, Abort is considered as completed.

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
