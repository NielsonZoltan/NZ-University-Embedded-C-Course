---
tags: [reference, function, hal, module-qspi]
status: stub
gen: f29c36ae6e38
---
# HAL_QSPI_Command

**Set the command configuration.**

```c
HAL_StatusTypeDef HAL_QSPI_Command(QSPI_HandleTypeDef *hqspi, QSPI_CommandTypeDef *cmd, uint32_t Timeout);
```

## Parameters
- `hqspi`: QSPI handle
- `cmd`: : structure that contains the command configuration information
- `Timeout`: Timeout duration

## Returns
HAL status

## Notes from ST
- This function is used only in Indirect Read or Write Modes

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
