---
tags: [reference, function, hal, module-tim]
status: stub
gen: 20f9c69309ea
---
# HAL_TIM_Encoder_Start_DMA

**Starts the TIM Encoder Interface in DMA mode.**

```c
HAL_StatusTypeDef HAL_TIM_Encoder_Start_DMA(TIM_HandleTypeDef *htim, uint32_t Channel, uint32_t *pData1, uint32_t *pData2, uint16_t Length);
```

## Parameters
- `htim`: TIM Encoder Interface handle
- `Channel`: TIM Channels to be enabled This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected TIM_CHANNEL_ALL: TIM Channel 1 and TIM Channel 2 are selected
- `pData1`: The destination Buffer address for IC1.
- `pData2`: The destination Buffer address for IC2.
- `Length`: The length of data to be transferred from TIM peripheral to memory.

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
