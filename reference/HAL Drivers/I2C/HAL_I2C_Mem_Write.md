---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 73d839343de3
---
# HAL_I2C_Mem_Write

**Write an amount of data in blocking mode to a specific memory address**

```c
HAL_StatusTypeDef HAL_I2C_Mem_Write(I2C_HandleTypeDef *hi2c, uint16_t DevAddress, uint16_t MemAddress, uint16_t MemAddSize, uint8_t *pData, uint16_t Size, uint32_t Timeout);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
- `DevAddress`: Target device address: The device 7 bits address value in datasheet must be shifted to the left before calling the interface
- `MemAddress`: Internal memory address
- `MemAddSize`: Size of internal memory address
- `pData`: Pointer to data buffer
- `Size`: Amount of data to be sent
- `Timeout`: Timeout duration

## Returns
HAL status

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
