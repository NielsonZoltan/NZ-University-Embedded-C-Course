---
tags: [reference, function, hal, module-smbus]
status: stub
gen: 92aa60ae7843
---
# HAL_SMBUS_MasterRxCpltCallback

**Master Rx Transfer completed callback.**

```c
void HAL_SMBUS_MasterRxCpltCallback(SMBUS_HandleTypeDef *hsmbus);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.

## Returns
None

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
