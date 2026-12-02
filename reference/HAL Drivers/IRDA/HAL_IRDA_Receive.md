---
tags: [reference, function, hal, module-irda]
status: stub
gen: 19bd6bef2d75
---
# HAL_IRDA_Receive

**Receive an amount of data in blocking mode.**

```c
HAL_StatusTypeDef HAL_IRDA_Receive(IRDA_HandleTypeDef *hirda, uint8_t *pData, uint16_t Size, uint32_t Timeout);
```

## Parameters
- `hirda`: Pointer to a IRDA_HandleTypeDef structure that contains the configuration information for the specified IRDA module.
- `pData`: Pointer to data buffer (u8 or u16 data elements).
- `Size`: Amount of data elements (u8 or u16) to be received.
- `Timeout`: Specify timeout value.

## Returns
HAL status

## Notes from ST
- When UART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the received data is handled as a set of u16. In this case, Size must reflect the number of u16 available through pData.

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
