---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 4f8eddcf385c
---
# HAL_I2C_Slave_Seq_Transmit_IT

**Sequential transmit in slave/device I2C mode an amount of data in non-blocking mode with Interrupt**

```c
HAL_StatusTypeDef HAL_I2C_Slave_Seq_Transmit_IT(I2C_HandleTypeDef *hi2c, uint8_t *pData, uint16_t Size, uint32_t XferOptions);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
- `pData`: Pointer to data buffer
- `Size`: Amount of data to be sent
- `XferOptions`: Options of Transfer, value of @ref I2C_XFEROPTIONS

## Returns
HAL status

## Notes from ST
- This interface allow to manage repeated start condition when a direction change during transfer

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
