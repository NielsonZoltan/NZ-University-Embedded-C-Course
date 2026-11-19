---
tags: [reference, function, hal, module-iwdg]
status: stub
gen: cbda34b30141
---
# HAL_IWDG_Refresh

**Refresh the IWDG.**

```c
HAL_StatusTypeDef HAL_IWDG_Refresh(IWDG_HandleTypeDef *hiwdg);
```

## Parameters
- `hiwdg`: pointer to a IWDG_HandleTypeDef structure that contains the configuration information for the specified IWDG module.

## Returns
HAL status

## Related
- [[HAL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_iwdg.c`
