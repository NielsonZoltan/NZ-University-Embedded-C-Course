---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 1cfb53d497c1
---
# HAL_I2C_AddrCallback

**Slave Address Match callback.**

```c
void HAL_I2C_AddrCallback(I2C_HandleTypeDef *hi2c, uint8_t TransferDirection, uint16_t AddrMatchCode);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
- `TransferDirection`: Master request Transfer Direction (Write/Read), value of @ref I2C_XFERDIRECTION
- `AddrMatchCode`: Address Match Code

## Returns
None

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
