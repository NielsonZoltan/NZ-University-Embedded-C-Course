---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 7c903e97565c
---
# HAL_I2CEx_ConfigDigitalFilter

**Configure I2C Digital noise filter.**

```c
HAL_StatusTypeDef HAL_I2CEx_ConfigDigitalFilter(I2C_HandleTypeDef *hi2c, uint32_t DigitalFilter);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2Cx peripheral.
- `DigitalFilter`: Coefficient of digital noise filter between Min_Data=0x00 and Max_Data=0x0F.

## Returns
HAL status

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c_ex.c`
