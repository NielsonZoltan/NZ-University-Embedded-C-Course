---
tags: [reference, function, hal, module-irda]
status: stub
gen: 12f77032f116
---
# HAL_IRDA_AbortTransmit

**Abort ongoing Transmit transfer (blocking mode).**

```c
HAL_StatusTypeDef HAL_IRDA_AbortTransmit(IRDA_HandleTypeDef *hirda);
```

## Parameters
- `hirda`: Pointer to a IRDA_HandleTypeDef structure that contains the configuration information for the specified UART module.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing Tx transfer started in Interrupt or DMA mode. This procedure performs following operations : - Disable IRDA Interrupts (Tx) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort (in case of transfer in DMA mode) - Set handle State to READY
- This procedure is executed in blocking mode : when exiting function, Abort is considered as completed.

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
