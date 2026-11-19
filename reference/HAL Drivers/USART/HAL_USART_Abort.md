---
tags: [reference, function, hal, module-usart]
status: stub
gen: 73fb2f7cb787
---
# HAL_USART_Abort

**Abort ongoing transfers (blocking mode).**

```c
HAL_StatusTypeDef HAL_USART_Abort(USART_HandleTypeDef *husart);
```

## Parameters
- `husart`: USART handle.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing transfer started in Interrupt or DMA mode. This procedure performs following operations : - Disable USART Interrupts (Tx and Rx) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort (in case of transfer in DMA mode) - Set handle State to READY
- This procedure is executed in blocking mode : when exiting function, Abort is considered as completed.

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
