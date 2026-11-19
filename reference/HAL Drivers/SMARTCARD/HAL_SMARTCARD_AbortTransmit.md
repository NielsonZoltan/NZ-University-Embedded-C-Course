---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: b0555591c78d
---
# HAL_SMARTCARD_AbortTransmit

**Abort ongoing Transmit transfer (blocking mode).**

```c
HAL_StatusTypeDef HAL_SMARTCARD_AbortTransmit(SMARTCARD_HandleTypeDef *hsmartcard);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing Tx transfer started in Interrupt or DMA mode. This procedure performs following operations : - Disable SMARTCARD Interrupts (Tx) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort (in case of transfer in DMA mode) - Set handle State to READY
- This procedure is executed in blocking mode : when exiting function, Abort is considered as completed.

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard.c`
