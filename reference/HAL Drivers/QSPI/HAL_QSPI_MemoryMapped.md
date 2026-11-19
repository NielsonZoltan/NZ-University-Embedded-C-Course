---
tags: [reference, function, hal, module-qspi]
status: stub
gen: c20594c4f52b
---
# HAL_QSPI_MemoryMapped

**Configure the Memory Mapped mode.**

```c
HAL_StatusTypeDef HAL_QSPI_MemoryMapped(QSPI_HandleTypeDef *hqspi, QSPI_CommandTypeDef *cmd, QSPI_MemoryMappedTypeDef *cfg);
```

## Parameters
- `hqspi`: QSPI handle
- `cmd`: structure that contains the command configuration information.
- `cfg`: structure that contains the memory mapped configuration information.

## Returns
HAL status

## Notes from ST
- This function is used only in Memory mapped Mode

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
