---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 10d495cd7a33
---
# HAL_QSPI_Transmit

**Transmit an amount of data in blocking mode.**

```c
HAL_StatusTypeDef HAL_QSPI_Transmit(QSPI_HandleTypeDef *hqspi, uint8_t *pData, uint32_t Timeout);
```

## Parameters
- `hqspi`: QSPI handle
- `pData`: pointer to data buffer
- `Timeout`: Timeout duration

## Returns
HAL status

## Notes from ST
- This function is used only in Indirect Write Mode

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
