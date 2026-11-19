---
tags: [reference, function, hal, module-irda]
status: stub
gen: fe0768513425
---
# HAL_IRDA_AbortTransmit_IT

**Abort ongoing Transmit transfer (Interrupt mode).**

```c
HAL_StatusTypeDef HAL_IRDA_AbortTransmit_IT(IRDA_HandleTypeDef *hirda);
```

## Parameters
- `hirda`: Pointer to a IRDA_HandleTypeDef structure that contains the configuration information for the specified UART module.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing Tx transfer started in Interrupt or DMA mode. This procedure performs following operations : - Disable IRDA Interrupts (Tx) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort_IT (in case of transfer in DMA mode) - Set handle State to READY - At abort completion, call user abort complete callback
- This procedure is executed in Interrupt mode, meaning that abort procedure could be considered as completed only when user abort complete callback is executed (not when exiting function).

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
