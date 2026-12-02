---
tags: [reference, function, hal, module-smbus]
status: stub
gen: abee9baa5fdd
---
# HAL_SMBUS_GetError

**Return the SMBUS error code.**

```c
uint32_t HAL_SMBUS_GetError(const SMBUS_HandleTypeDef *hsmbus);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.

## Returns
SMBUS Error Code

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
