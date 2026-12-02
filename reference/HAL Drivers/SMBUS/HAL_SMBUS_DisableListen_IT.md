---
tags: [reference, function, hal, module-smbus]
status: stub
gen: fbf0ce9c59ff
---
# HAL_SMBUS_DisableListen_IT

**Disable the Address listen mode with Interrupt.**

```c
HAL_StatusTypeDef HAL_SMBUS_DisableListen_IT(SMBUS_HandleTypeDef *hsmbus);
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
