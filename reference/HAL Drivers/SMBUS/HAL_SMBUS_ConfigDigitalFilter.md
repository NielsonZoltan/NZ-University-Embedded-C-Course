---
tags: [reference, function, hal, module-smbus]
status: stub
gen: e14830d7ea89
---
# HAL_SMBUS_ConfigDigitalFilter

**Configure Digital noise filter.**

```c
HAL_StatusTypeDef HAL_SMBUS_ConfigDigitalFilter(SMBUS_HandleTypeDef *hsmbus, uint32_t DigitalFilter);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `DigitalFilter`: Coefficient of digital noise filter between Min_Data=0x00 and Max_Data=0x0F.

## Returns
HAL status

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
