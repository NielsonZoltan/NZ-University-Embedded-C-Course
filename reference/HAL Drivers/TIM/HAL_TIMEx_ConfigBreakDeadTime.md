---
tags: [reference, function, hal, module-tim]
status: stub
gen: bba33bffdb29
---
# HAL_TIMEx_ConfigBreakDeadTime

**Configures the Break feature, dead time, Lock level, OSSI/OSSR State and the AOE(automatic output enable).**

```c
HAL_StatusTypeDef HAL_TIMEx_ConfigBreakDeadTime(TIM_HandleTypeDef *htim, const TIM_BreakDeadTimeConfigTypeDef *sBreakDeadTimeConfig);
```

## Parameters
- `htim`: TIM handle
- `sBreakDeadTimeConfig`: pointer to a TIM_ConfigBreakDeadConfigTypeDef structure that contains the BDTR Register configuration information for the TIM peripheral.

## Returns
HAL status

## Notes from ST
- Interrupts can be generated when an active level is detected on the break input, the break 2 input or the system break input. Break interrupt can be enabled by calling the @ref __HAL_TIM_ENABLE_IT macro.

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
