---
tags: [reference, function, hal, module-tim]
status: stub
gen: 8ec848bd409d
---
# HAL_TIMEx_ConfigBreakInput

**Configures the break input source.**

```c
HAL_StatusTypeDef HAL_TIMEx_ConfigBreakInput(TIM_HandleTypeDef *htim, uint32_t BreakInput, const TIMEx_BreakInputConfigTypeDef *sBreakInputConfig);
```

## Parameters
- `htim`: TIM handle.
- `BreakInput`: Break input to configure This parameter can be one of the following values: TIM_BREAKINPUT_BRK: Timer break input TIM_BREAKINPUT_BRK2: Timer break 2 input
- `sBreakInputConfig`: Break input source configuration

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
