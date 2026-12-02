---
tags: [reference, function, hal, module-wwdg]
status: stub
gen: 1b07f71ababe
---
# HAL_WWDG_EarlyWakeupCallback

**WWDG Early Wakeup callback.**

```c
void HAL_WWDG_EarlyWakeupCallback(WWDG_HandleTypeDef *hwwdg);
```

## Parameters
- `hwwdg`: pointer to a WWDG_HandleTypeDef structure that contains the configuration information for the specified WWDG module.

## Returns
None

## Related
- [[HAL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_wwdg.c`
