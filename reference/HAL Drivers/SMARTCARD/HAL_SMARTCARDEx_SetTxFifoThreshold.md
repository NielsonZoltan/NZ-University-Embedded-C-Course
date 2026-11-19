---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: da7f3f5f49af
---
# HAL_SMARTCARDEx_SetTxFifoThreshold

**Set the TXFIFO threshold.**

```c
HAL_StatusTypeDef HAL_SMARTCARDEx_SetTxFifoThreshold(SMARTCARD_HandleTypeDef *hsmartcard, uint32_t Threshold);
```

## Parameters
- `hsmartcard`: SMARTCARD handle.
- `Threshold`: TX FIFO threshold value This parameter can be one of the following values: SMARTCARD_TXFIFO_THRESHOLD_1_8 SMARTCARD_TXFIFO_THRESHOLD_1_4 SMARTCARD_TXFIFO_THRESHOLD_1_2 SMARTCARD_TXFIFO_THRESHOLD_3_4 SMARTCARD_TXFIFO_THRESHOLD_7_8 SMARTCARD_TXFIFO_THRESHOLD_8_8

## Returns
HAL status

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard_ex.c`
