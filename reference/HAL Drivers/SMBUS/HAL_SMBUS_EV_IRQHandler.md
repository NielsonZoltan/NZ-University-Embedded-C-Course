---
tags: [reference, function, hal, module-smbus]
status: stub
gen: edf1eb0d09ce
---
# HAL_SMBUS_EV_IRQHandler

**Handle SMBUS event interrupt request.**

```c
void HAL_SMBUS_EV_IRQHandler(SMBUS_HandleTypeDef *hsmbus);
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
