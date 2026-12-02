---
tags: [reference, function, hal, module-qspi]
status: stub
gen: d1be78d2cf78
---
# HAL_QSPI_AutoPolling

**Configure the QSPI Automatic Polling Mode in blocking mode.**

```c
HAL_StatusTypeDef HAL_QSPI_AutoPolling(QSPI_HandleTypeDef *hqspi, QSPI_CommandTypeDef *cmd, QSPI_AutoPollingTypeDef *cfg, uint32_t Timeout);
```

## Parameters
- `hqspi`: QSPI handle
- `cmd`: structure that contains the command configuration information.
- `cfg`: structure that contains the polling configuration information.
- `Timeout`: Timeout duration

## Returns
HAL status

## Notes from ST
- This function is used only in Automatic Polling Mode

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
