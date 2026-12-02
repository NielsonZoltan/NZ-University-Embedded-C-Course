---
tags: [reference, function, hal, module-dma]
status: stub
gen: 79fd9abe625b
---
# HAL_DMA_UnRegisterCallback

**UnRegister callbacks**

```c
HAL_StatusTypeDef HAL_DMA_UnRegisterCallback(DMA_HandleTypeDef *hdma, HAL_DMA_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA Channel.
- `CallbackID`: User Callback identifier a HAL_DMA_CallbackIDTypeDef ENUM as parameter.

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma.c`
