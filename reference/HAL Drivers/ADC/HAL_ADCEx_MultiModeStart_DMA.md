---
tags: [reference, function, hal, module-adc]
status: stub
gen: f5c818492094
---
# HAL_ADCEx_MultiModeStart_DMA

**Enable ADC, start MultiMode conversion and transfer regular results through DMA.**

```c
HAL_StatusTypeDef HAL_ADCEx_MultiModeStart_DMA(ADC_HandleTypeDef *hadc, uint32_t *pData, uint32_t Length);
```

## Parameters
- `hadc`: ADC handle of ADC master (handle of ADC slave must not be used)
- `pData`: Destination Buffer address.
- `Length`: Length of data to be transferred from ADC peripheral to memory.

## Returns
HAL status

## Notes from ST
- Multimode must have been previously configured using HAL_ADCEx_MultiModeConfigChannel() function. Interruptions enabled in this function: overrun, DMA half transfer, DMA transfer complete. Each of these interruptions has its dedicated callback function.
- State field of Slave ADC handle is not updated in this configuration: user should not rely on it for information related to Slave regular conversions.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
