---
tags: [reference, function, hal, module-usart]
status: stub
gen: 7d035f2c18d9
---
# HAL_USART_Abort_IT

**Abort ongoing transfers (Interrupt mode).**

```c
HAL_StatusTypeDef HAL_USART_Abort_IT(USART_HandleTypeDef *husart);
```

## Parameters
- `husart`: USART handle.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing transfer started in Interrupt or DMA mode. This procedure performs following operations : - Disable USART Interrupts (Tx and Rx) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort_IT (in case of transfer in DMA mode) - Set handle State to READY - At abort completion, call user abort complete callback
- This procedure is executed in Interrupt mode, meaning that abort procedure could be considered as completed only when user abort complete callback is executed (not when exiting function).

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
