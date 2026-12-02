---
tags: [reference, function, hal, module-smbus]
status: stub
gen: 68b64d7a5236
---
# HAL_SMBUS_Slave_Transmit_IT

**Transmit in slave/device SMBUS mode an amount of data in non-blocking mode with Interrupt.**

```c
HAL_StatusTypeDef HAL_SMBUS_Slave_Transmit_IT(SMBUS_HandleTypeDef *hsmbus, uint8_t *pData, uint16_t Size, uint32_t XferOptions);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `pData`: Pointer to data buffer
- `Size`: Amount of data to be sent
- `XferOptions`: Options of Transfer, value of @ref SMBUS_XferOptions_definition

## Returns
HAL status

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
