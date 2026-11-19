---
tags: [reference, function, hal, module-i2c]
status: stub
gen: bbb33242457c
---
# HAL_I2C_EV_IRQHandler

**This function handles I2C event interrupt request.**

```c
void HAL_I2C_EV_IRQHandler(I2C_HandleTypeDef *hi2c);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.

## Returns
None

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
