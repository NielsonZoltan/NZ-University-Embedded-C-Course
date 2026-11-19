---
tags: [reference, function, hal, module-tim]
status: stub
gen: 0dc7bcdea9df
---
# HAL_TIM_OC_Start_DMA

**Starts the TIM Output Compare signal generation in DMA mode.**

```c
HAL_StatusTypeDef HAL_TIM_OC_Start_DMA(TIM_HandleTypeDef *htim, uint32_t Channel, const uint32_t *pData, uint16_t Length);
```

## Parameters
- `htim`: TIM Output Compare handle
- `Channel`: TIM Channel to be enabled This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected TIM_CHANNEL_3: TIM Channel 3 selected TIM_CHANNEL_4: TIM Channel 4 selected
- `pData`: The source Buffer address.
- `Length`: The length of data to be transferred from memory to TIM peripheral

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
