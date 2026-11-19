---
tags: [reference, function, hal, module-adc]
status: stub
gen: 72552a5dce74
---
# HAL_ADC_Start_DMA

**Enable ADC, start conversion of regular group and transfer result through DMA.**

```c
HAL_StatusTypeDef HAL_ADC_Start_DMA(ADC_HandleTypeDef *hadc, uint32_t *pData, uint32_t Length);
```

## Parameters
- `hadc`: ADC handle
- `pData`: Destination Buffer address.
- `Length`: Number of data to be transferred from ADC peripheral to memory

## Returns
HAL status.

## Notes from ST
- Interruptions enabled in this function: overrun (if applicable), DMA half transfer, DMA transfer complete. Each of these interruptions has its dedicated callback function.
- Case of multimode enabled (when multimode feature is available): HAL_ADC_Start_DMA() is designed for single-ADC mode only. For multimode, the dedicated HAL_ADCEx_MultiModeStart_DMA() function must be used.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
