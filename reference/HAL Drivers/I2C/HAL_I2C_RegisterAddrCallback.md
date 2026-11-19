---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 233e741e6eab
---
# HAL_I2C_RegisterAddrCallback

**Register the Slave Address Match I2C Callback To be used instead of the weak HAL_I2C_AddrCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_I2C_RegisterAddrCallback(I2C_HandleTypeDef *hi2c, pI2C_AddrCallbackTypeDef pCallback);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
- `pCallback`: pointer to the Address Match Callback function

## Returns
HAL status

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
