---
tags: [reference, function, hal, module-opamp]
status: stub
gen: 780786469f65
---
# HAL_OPAMP_Init

**Initializes the OPAMP according to the specified parameters in the OPAMP_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_OPAMP_Init(OPAMP_HandleTypeDef *hopamp);
```

## Parameters
- `hopamp`: OPAMP handle

## Returns
HAL status

## Notes from ST
- If the selected opamp is locked, initialization can't be performed. To unlock the configuration, perform a system reset.

## Related
- [[HAL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_opamp.c`
