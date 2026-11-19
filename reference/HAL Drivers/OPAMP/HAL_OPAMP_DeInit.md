---
tags: [reference, function, hal, module-opamp]
status: stub
gen: e743508fbcdd
---
# HAL_OPAMP_DeInit

**DeInitialize the OPAMP peripheral.**

```c
HAL_StatusTypeDef HAL_OPAMP_DeInit(OPAMP_HandleTypeDef *hopamp);
```

## Parameters
- `hopamp`: OPAMP handle

## Returns
HAL status

## Notes from ST
- Deinitialization can be performed if the OPAMP configuration is locked. (the lock is SW in L4)

## Related
- [[HAL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_opamp.c`
