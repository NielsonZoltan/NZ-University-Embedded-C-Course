---
tags: [reference, function, hal, module-tim]
status: stub
gen: 92324871e282
---
# HAL_TIM_OnePulse_Start_IT

**Starts the TIM One Pulse signal generation in interrupt mode.**

```c
HAL_StatusTypeDef HAL_TIM_OnePulse_Start_IT(TIM_HandleTypeDef *htim, uint32_t OutputChannel);
```

## Parameters
- `htim`: TIM One Pulse handle
- `OutputChannel`: See note above

## Returns
HAL status

## Notes from ST
- Though OutputChannel parameter is deprecated and ignored by the function it has been kept to avoid HAL_TIM API compatibility break.
- The pulse output channel is determined when calling

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
