---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 8bf691051fcb
---
# HAL_QSPI_Init

**Initialize the QSPI mode according to the specified parameters in the QSPI_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_QSPI_Init(QSPI_HandleTypeDef *hqspi);
```

## Parameters
- `hqspi`: QSPI handle

## Returns
HAL status

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
