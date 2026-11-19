---
tags: [reference, function, hal, module-adc]
status: stub
gen: ca2fd6e0d5fb
---
# HAL_ADC_ErrorCallback

**ADC error callback in non-blocking mode (ADC conversion with interruption or transfer by DMA).**

```c
void HAL_ADC_ErrorCallback(ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle

## Returns
None

## Notes from ST
- In case of error due to overrun when using ADC with DMA transfer (HAL ADC handle parameter "ErrorCode" to state "HAL_ADC_ERROR_OVR"): - Reinitialize the DMA using function "HAL_ADC_Stop_DMA()". - If needed, restart a new ADC conversion using function "HAL_ADC_Start_DMA()" (this function is also clearing overrun flag)

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
