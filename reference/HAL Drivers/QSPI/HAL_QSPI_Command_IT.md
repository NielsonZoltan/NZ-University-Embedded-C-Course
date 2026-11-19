---
tags: [reference, function, hal, module-qspi]
status: stub
gen: eec35cfa47c4
---
# HAL_QSPI_Command_IT

**Set the command configuration in interrupt mode.**

```c
HAL_StatusTypeDef HAL_QSPI_Command_IT(QSPI_HandleTypeDef *hqspi, QSPI_CommandTypeDef *cmd);
```

## Parameters
- `hqspi`: QSPI handle
- `cmd`: structure that contains the command configuration information

## Returns
HAL status

## Notes from ST
- This function is used only in Indirect Read or Write Modes

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
