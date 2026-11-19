---
tags: [reference, function, hal, module-iwdg]
status: stub
gen: ea9ea56f3bdc
---
# HAL_IWDG_Init

**Initialize the IWDG according to the specified parameters in the IWDG_InitTypeDef and start watchdog. Before exiting function, watchdog is refreshed in order to have correct time base.**

```c
HAL_StatusTypeDef HAL_IWDG_Init(IWDG_HandleTypeDef *hiwdg);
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
