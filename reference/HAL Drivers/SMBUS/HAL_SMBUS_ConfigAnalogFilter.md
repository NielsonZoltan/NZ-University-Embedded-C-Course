---
tags: [reference, function, hal, module-smbus]
status: stub
gen: 551dc9d34655
---
# HAL_SMBUS_ConfigAnalogFilter

**Configure Analog noise filter.**

```c
HAL_StatusTypeDef HAL_SMBUS_ConfigAnalogFilter(SMBUS_HandleTypeDef *hsmbus, uint32_t AnalogFilter);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `AnalogFilter`: This parameter can be one of the following values: SMBUS_ANALOGFILTER_ENABLE SMBUS_ANALOGFILTER_DISABLE

## Returns
HAL status

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
