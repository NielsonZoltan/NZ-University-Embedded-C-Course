---
tags: [reference, function, hal, module-spi]
status: stub
gen: 923480f266bf
---
# HAL_SPI_Abort_IT

**Abort ongoing transfer (Interrupt mode).**

```c
HAL_StatusTypeDef HAL_SPI_Abort_IT(SPI_HandleTypeDef *hspi);
```

## Parameters
- `hspi`: SPI handle.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing transfer (Tx and Rx), started in Interrupt or DMA mode. This procedure performs following operations : - Disable SPI Interrupts (depending of transfer direction) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort_IT (in case of transfer in DMA mode) - Set handle State to READY - At abort completion, call user abort complete callback
- This procedure is executed in Interrupt mode, meaning that abort procedure could be considered as completed only when user abort complete callback is executed (not when exiting function).

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
