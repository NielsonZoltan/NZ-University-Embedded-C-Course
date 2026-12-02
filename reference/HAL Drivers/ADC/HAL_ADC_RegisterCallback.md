---
tags: [reference, function, hal, module-adc]
status: stub
gen: 6e9ece0d9f59
---
# HAL_ADC_RegisterCallback

**Register a User ADC Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_ADC_RegisterCallback(ADC_HandleTypeDef *hadc, HAL_ADC_CallbackIDTypeDef CallbackID, pADC_CallbackTypeDef pCallback);
```

## Parameters
- `hadc`: Pointer to a ADC_HandleTypeDef structure that contains the configuration information for the specified ADC.
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_ADC_CONVERSION_COMPLETE_CB_ID ADC conversion complete callback ID HAL_ADC_CONVERSION_HALF_CB_ID ADC conversion DMA half-transfer callback ID HAL_ADC_LEVEL_OUT_OF_WINDOW_1_CB_ID ADC analog watchdog 1 callback ID HAL_ADC_ERROR_CB_ID ADC error callback ID HAL_ADC_INJ_CONVERSION_COMPLETE_CB_ID ADC group injected conversion complete callback ID HAL_ADC_INJ_QUEUE_OVEFLOW_CB_ID ADC group injected context queue overflow callback ID HAL_ADC_LEVEL_OUT_OF_WINDOW_2_CB_ID ADC analog watchdog 2 callback ID HAL_ADC_LEVEL_OUT_OF_WINDOW_3_CB_ID ADC analog watchdog 3 callback ID HAL_ADC_END_OF_SAMPLING_CB_ID ADC end of sampling callback ID HAL_ADC_MSPINIT_CB_ID ADC Msp Init callback ID HAL_ADC_MSPDEINIT_CB_ID ADC Msp DeInit callback ID HAL_ADC_MSPINIT_CB_ID MspInit callback ID HAL_ADC_MSPDEINIT_CB_ID MspDeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
