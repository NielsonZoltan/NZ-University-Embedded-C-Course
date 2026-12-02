---
tags: [reference, function, hal, module-qspi]
status: stub
gen: f1f88750c4bb
---
# HAL_QSPI_Receive_DMA

**Receive an amount of data in non-blocking mode with DMA.**

```c
HAL_StatusTypeDef HAL_QSPI_Receive_DMA(QSPI_HandleTypeDef *hqspi, uint8_t *pData);
```

## Parameters
- `hqspi`: QSPI handle
- `pData`: pointer to data buffer.

## Returns
HAL status

## Notes from ST
- This function is used only in Indirect Read Mode
- If DMA peripheral access is configured as halfword, the number of data and the fifo threshold should be aligned on halfword
- If DMA peripheral access is configured as word, the number of data and the fifo threshold should be aligned on word

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
