---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 7eb10152c0a9
---
# HAL_I2CEx_DisableWakeUp

**Disable I2C wakeup from Stop mode(s).**

```c
HAL_StatusTypeDef HAL_I2CEx_DisableWakeUp(I2C_HandleTypeDef *hi2c);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2Cx peripheral.

## Returns
HAL status

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c_ex.c`
