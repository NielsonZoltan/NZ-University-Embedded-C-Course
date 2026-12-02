---
tags: [reference, function, hal, module-tim]
status: stub
gen: bdf078f47882
---
# HAL_TIMEx_HallSensor_Start_DMA

**Starts the TIM Hall Sensor Interface in DMA mode.**

```c
HAL_StatusTypeDef HAL_TIMEx_HallSensor_Start_DMA(TIM_HandleTypeDef *htim, uint32_t *pData, uint16_t Length);
```

## Parameters
- `htim`: TIM Hall Sensor Interface handle
- `pData`: The destination Buffer address.
- `Length`: The length of data to be transferred from TIM peripheral to memory.

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
