---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 7bda90ad64c7
---
# HAL_QSPI_Transmit_IT

**Send an amount of data in non-blocking mode with interrupt.**

```c
HAL_StatusTypeDef HAL_QSPI_Transmit_IT(QSPI_HandleTypeDef *hqspi, uint8_t *pData);
```

## Parameters
- `hqspi`: QSPI handle
- `pData`: pointer to data buffer

## Returns
HAL status

## Notes from ST
- This function is used only in Indirect Write Mode

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
