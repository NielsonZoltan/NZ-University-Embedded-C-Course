---
tags: [reference, function, hal, module-smbus]
status: stub
gen: 73cf96243c6f
---
# HAL_SMBUS_IsDeviceReady

**Check if target device is ready for communication.**

```c
HAL_StatusTypeDef HAL_SMBUS_IsDeviceReady(SMBUS_HandleTypeDef *hsmbus, uint16_t DevAddress, uint32_t Trials, uint32_t Timeout);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `DevAddress`: Target device address: The device 7 bits address value in datasheet must be shifted to the left before calling the interface
- `Trials`: Number of trials
- `Timeout`: Timeout duration

## Returns
HAL status

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
