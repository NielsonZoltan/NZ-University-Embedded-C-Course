---
tags: [reference, function, hal, module-smbus]
status: stub
gen: f80511699307
---
# HAL_SMBUS_Init

**Initialize the SMBUS according to the specified parameters in the SMBUS_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_SMBUS_Init(SMBUS_HandleTypeDef *hsmbus);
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
