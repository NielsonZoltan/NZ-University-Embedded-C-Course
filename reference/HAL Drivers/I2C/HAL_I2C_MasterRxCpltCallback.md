---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 751ec07012cf
---
# HAL_I2C_MasterRxCpltCallback

**Master Rx Transfer completed callback.**

```c
void HAL_I2C_MasterRxCpltCallback(I2C_HandleTypeDef *hi2c);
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
