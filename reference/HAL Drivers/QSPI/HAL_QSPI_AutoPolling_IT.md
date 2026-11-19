---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 6e56d25f57cd
---
# HAL_QSPI_AutoPolling_IT

**Configure the QSPI Automatic Polling Mode in non-blocking mode.**

```c
HAL_StatusTypeDef HAL_QSPI_AutoPolling_IT(QSPI_HandleTypeDef *hqspi, QSPI_CommandTypeDef *cmd, QSPI_AutoPollingTypeDef *cfg);
```

## Parameters
- `hqspi`: QSPI handle
- `cmd`: structure that contains the command configuration information.
- `cfg`: structure that contains the polling configuration information.

## Returns
HAL status

## Notes from ST
- This function is used only in Automatic Polling Mode

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
