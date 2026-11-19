---
tags: [reference, function, ll, module-adc]
status: stub
gen: 748ac1e74916
---
# LL_ADC_INJ_SetTriggerSource

**Set ADC group injected conversion trigger source: internal (SW start) or from external peripheral (timer event, external interrupt line).**

```c
void LL_ADC_INJ_SetTriggerSource(ADC_TypeDef *ADCx, uint32_t TriggerSource);
```

## Parameters
- `ADCx`: ADC instance
- `TriggerSource`: This parameter can be one of the following values: LL_ADC_INJ_TRIG_SOFTWARE LL_ADC_INJ_TRIG_EXT_TIM1_TRGO LL_ADC_INJ_TRIG_EXT_TIM1_TRGO2 LL_ADC_INJ_TRIG_EXT_TIM1_CH4 LL_ADC_INJ_TRIG_EXT_TIM2_TRGO LL_ADC_INJ_TRIG_EXT_TIM2_CH1 LL_ADC_INJ_TRIG_EXT_TIM3_TRGO LL_ADC_INJ_TRIG_EXT_TIM3_CH1 LL_ADC_INJ_TRIG_EXT_TIM3_CH3 LL_ADC_INJ_TRIG_EXT_TIM3_CH4 LL_ADC_INJ_TRIG_EXT_TIM4_TRGO LL_ADC_INJ_TRIG_EXT_TIM6_TRGO LL_ADC_INJ_TRIG_EXT_TIM8_CH4 LL_ADC_INJ_TRIG_EXT_TIM8_TRGO LL_ADC_INJ_TRIG_EXT_TIM8_TRGO2 LL_ADC_INJ_TRIG_EXT_TIM15_TRGO LL_ADC_INJ_TRIG_EXT_EXTI_LINE15

## Returns
None

## Notes from ST
- On this STM32 series, setting trigger source to external trigger also set trigger polarity to rising edge (default setting for compatibility with some ADC on other STM32 series having this setting set by HW default value). In case of need to modify trigger edge, use function @ref LL_ADC_INJ_SetTriggerEdge().
- Availability of parameters of trigger sources from timer depends on timers availability on the selected device.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must not be disabled. Can be enabled with or without conversion on going on either groups regular or injected.

## Registers it touches
- `JSQR` `JEXTEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
