---
tags: [reference, function, hal, module-i2c]
status: stub
gen: eb1b1e19215a
---
# HAL_I2C_Master_Abort_IT

**Abort a master or memory I2C IT or DMA process communication with Interrupt.**

```c
HAL_StatusTypeDef HAL_I2C_Master_Abort_IT(I2C_HandleTypeDef *hi2c, uint16_t DevAddress);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
- `DevAddress`: Target device address: The device 7 bits address value in datasheet must be shifted to the left before calling the interface

## Returns
HAL status

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
