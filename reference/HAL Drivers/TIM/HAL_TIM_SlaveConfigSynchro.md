---
tags: [reference, function, hal, module-tim]
status: stub
gen: ccc53b139914
---
# HAL_TIM_SlaveConfigSynchro

**Configures the TIM in Slave mode**

```c
HAL_StatusTypeDef HAL_TIM_SlaveConfigSynchro(TIM_HandleTypeDef *htim, const TIM_SlaveConfigTypeDef *sSlaveConfig);
```

## Parameters
- `htim`: TIM handle.
- `sSlaveConfig`: pointer to a TIM_SlaveConfigTypeDef structure that contains the selected trigger (internal trigger input, filtered timer input or external trigger input) and the Slave mode (Disable, Reset, Gated, Trigger, External clock mode 1).

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
