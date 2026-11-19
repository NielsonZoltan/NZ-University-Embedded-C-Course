---
tags: [reference, function, hal, module-wwdg]
status: stub
gen: 384e2faeac90
---
# HAL_WWDG_MspInit

**Initialize the WWDG MSP.**

```c
void HAL_WWDG_MspInit(WWDG_HandleTypeDef *hwwdg);
```

## Parameters
- `hwwdg`: pointer to a WWDG_HandleTypeDef structure that contains the configuration information for the specified WWDG module.

## Returns
None

## Notes from ST
- When rewriting this function in user file, mechanism may be added to avoid multiple initialize when HAL_WWDG_Init function is called again to change parameters.

## Related
- [[HAL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_wwdg.c`
