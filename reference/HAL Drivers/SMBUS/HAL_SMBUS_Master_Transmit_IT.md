---
tags: [reference, function, hal, module-smbus]
status: stub
gen: a22d80a18d5e
---
# HAL_SMBUS_Master_Transmit_IT

**Transmit in master/host SMBUS mode an amount of data in non-blocking mode with Interrupt.**

```c
HAL_StatusTypeDef HAL_SMBUS_Master_Transmit_IT(SMBUS_HandleTypeDef *hsmbus, uint16_t DevAddress, uint8_t *pData, uint16_t Size, uint32_t XferOptions);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `DevAddress`: Target device address: The device 7 bits address value in datasheet must be shifted to the left before calling the interface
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
