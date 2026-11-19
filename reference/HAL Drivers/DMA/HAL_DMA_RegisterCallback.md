---
tags: [reference, function, hal, module-dma]
status: stub
gen: af79a93dca7d
---
# HAL_DMA_RegisterCallback

**Register callbacks**

```c
HAL_StatusTypeDef HAL_DMA_RegisterCallback(DMA_HandleTypeDef *hdma, HAL_DMA_CallbackIDTypeDef CallbackID, void (* pCallback);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA Channel.
- `CallbackID`: User Callback identifier a HAL_DMA_CallbackIDTypeDef ENUM as parameter.
- `pCallback`: Pointer to private callback function which has pointer to a DMA_HandleTypeDef structure as parameter.

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma.c`
