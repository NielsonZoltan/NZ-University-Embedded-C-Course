---
tags: [reference, function, hal, module-smbus]
status: stub
gen: 256df5a6e0a5
---
# HAL_SMBUS_DeInit

**DeInitialize the SMBUS peripheral.**

```c
HAL_StatusTypeDef HAL_SMBUS_DeInit(SMBUS_HandleTypeDef *hsmbus);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.

## Returns
HAL status

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
