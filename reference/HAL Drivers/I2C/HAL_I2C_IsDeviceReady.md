---
tags: [reference, function, hal, module-i2c]
status: stub
gen: a424604f5c61
---
# HAL_I2C_IsDeviceReady

**Checks if target device is ready for communication.**

```c
HAL_StatusTypeDef HAL_I2C_IsDeviceReady(I2C_HandleTypeDef *hi2c, uint16_t DevAddress, uint32_t Trials, uint32_t Timeout);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
- `DevAddress`: Target device address: The device 7 bits address value in datasheet must be shifted to the left before calling the interface
- `Trials`: Number of trials
- `Timeout`: Timeout duration

## Returns
HAL status

## Notes from ST
- This function is used with Memory devices

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
