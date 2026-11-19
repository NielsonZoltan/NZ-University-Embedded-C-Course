---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: 1a7de70b07c8
---
# HAL_SMARTCARD_Transmit_IT

**Send an amount of data in interrupt mode.**

```c
HAL_StatusTypeDef HAL_SMARTCARD_Transmit_IT(SMARTCARD_HandleTypeDef *hsmartcard, const uint8_t *pData, uint16_t Size);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.
- `pData`: pointer to data buffer.
- `Size`: amount of data to be sent.

## Returns
HAL status

## Notes from ST
- When FIFO mode is disabled, USART interrupt is generated whenever USART_TDR register is empty, i.e one interrupt per data to transmit.
- When FIFO mode is enabled, USART interrupt is generated whenever TXFIFO threshold reached. In that case the interrupt rate depends on TXFIFO threshold configuration.
- This function sets the hsmartcard->TxIsr function pointer according to the FIFO mode (data transmission processing depends on FIFO mode).

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard.c`
