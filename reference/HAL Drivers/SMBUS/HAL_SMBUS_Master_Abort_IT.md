---
tags: [reference, function, hal, module-smbus]
status: stub
gen: f2a109538beb
---
# HAL_SMBUS_Master_Abort_IT

**Abort a master/host SMBUS process communication with Interrupt.**

```c
HAL_StatusTypeDef HAL_SMBUS_Master_Abort_IT(SMBUS_HandleTypeDef *hsmbus, uint16_t DevAddress);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `DevAddress`: Target device address: The device 7 bits address value in datasheet must be shifted to the left before calling the interface

## Returns
HAL status

## Notes from ST
- This abort can be called only if state is ready

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
