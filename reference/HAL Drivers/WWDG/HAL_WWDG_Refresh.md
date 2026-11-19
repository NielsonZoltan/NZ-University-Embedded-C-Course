---
tags: [reference, function, hal, module-wwdg]
status: stub
gen: e00525b174a7
---
# HAL_WWDG_Refresh

**Refresh the WWDG.**

```c
HAL_StatusTypeDef HAL_WWDG_Refresh(WWDG_HandleTypeDef *hwwdg);
```

## Parameters
- `hwwdg`: pointer to a WWDG_HandleTypeDef structure that contains the configuration information for the specified WWDG module.

## Returns
HAL status

## Related
- [[HAL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_wwdg.c`
