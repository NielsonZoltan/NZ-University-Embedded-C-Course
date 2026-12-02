---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: 425964de7e7a
---
# HAL_SMARTCARD_Receive_DMA

**Receive an amount of data in DMA mode.**

```c
HAL_StatusTypeDef HAL_SMARTCARD_Receive_DMA(SMARTCARD_HandleTypeDef *hsmartcard, uint8_t *pData, uint16_t Size);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.
- `pData`: pointer to data buffer.
- `Size`: amount of data to be received.

## Returns
HAL status

## Notes from ST
- The SMARTCARD-associated USART parity is enabled (PCE = 1), the received data contain the parity bit (MSB position).

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard.c`
