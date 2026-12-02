---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 7922d0d30f64
---
# HAL_QSPI_RegisterCallback

**Register a User QSPI Callback To be used to override the weak predefined callback**

```c
HAL_StatusTypeDef HAL_QSPI_RegisterCallback (QSPI_HandleTypeDef *hqspi, HAL_QSPI_CallbackIDTypeDef CallbackId, pQSPI_CallbackTypeDef pCallback);
```

## Parameters
- `hqspi`: QSPI handle
- `CallbackId`: ID of the callback to be registered This parameter can be one of the following values: HAL_QSPI_ERROR_CB_ID QSPI Error Callback ID HAL_QSPI_ABORT_CB_ID QSPI Abort Callback ID HAL_QSPI_FIFO_THRESHOLD_CB_ID QSPI FIFO Threshold Callback ID HAL_QSPI_CMD_CPLT_CB_ID QSPI Command Complete Callback ID HAL_QSPI_RX_CPLT_CB_ID QSPI Rx Complete Callback ID HAL_QSPI_TX_CPLT_CB_ID QSPI Tx Complete Callback ID HAL_QSPI_RX_HALF_CPLT_CB_ID QSPI Rx Half Complete Callback ID HAL_QSPI_TX_HALF_CPLT_CB_ID QSPI Tx Half Complete Callback ID HAL_QSPI_STATUS_MATCH_CB_ID QSPI Status Match Callback ID HAL_QSPI_TIMEOUT_CB_ID QSPI Timeout Callback ID HAL_QSPI_MSP_INIT_CB_ID QSPI MspInit callback ID HAL_QSPI_MSP_DEINIT_CB_ID QSPI MspDeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
status

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
