---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: 113ec0b2e9b0
---
# HAL_SMARTCARDEx_SetRxFifoThreshold

**Set the RXFIFO threshold.**

```c
HAL_StatusTypeDef HAL_SMARTCARDEx_SetRxFifoThreshold(SMARTCARD_HandleTypeDef *hsmartcard, uint32_t Threshold);
```

## Parameters
- `hsmartcard`: SMARTCARD handle.
- `Threshold`: RX FIFO threshold value This parameter can be one of the following values: SMARTCARD_RXFIFO_THRESHOLD_1_8 SMARTCARD_RXFIFO_THRESHOLD_1_4 SMARTCARD_RXFIFO_THRESHOLD_1_2 SMARTCARD_RXFIFO_THRESHOLD_3_4 SMARTCARD_RXFIFO_THRESHOLD_7_8 SMARTCARD_RXFIFO_THRESHOLD_8_8

## Returns
HAL status

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard_ex.c`
