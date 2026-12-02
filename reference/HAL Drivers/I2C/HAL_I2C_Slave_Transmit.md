---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 04633d08ea3f
---
# HAL_I2C_Slave_Transmit

**Transmits in slave mode an amount of data in blocking mode.**

```c
HAL_StatusTypeDef HAL_I2C_Slave_Transmit(I2C_HandleTypeDef *hi2c, uint8_t *pData, uint16_t Size, uint32_t Timeout);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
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
